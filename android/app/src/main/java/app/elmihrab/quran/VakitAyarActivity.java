package app.elmihrab.quran;

import android.Manifest;
import android.app.Activity;
import android.app.AlarmManager;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.provider.Settings;
import android.widget.Toast;

/** Web tarafı (el-Mihrâb vakit ayarları) buraya şu bağlantıyla gelir:
 *  intent://vakit?ac=1&ilce=9541&ad=Kadıköy&g=YYYYMMDDhhmm×6,…#Intent;scheme=elmihrab;package=app.elmihrab.quran;end
 *  Görünmez; ayarı kaydeder, gerekirse bildirim izni ister, bildirimi gösterir ve kapanır. */
public class VakitAyarActivity extends Activity {
    private static final int IZIN = 41;

    @Override
    protected void onCreate(Bundle s) {
        super.onCreate(s);
        Uri u = getIntent() != null ? getIntent().getData() : null;
        if (u == null || !"vakit".equals(u.getHost())) { finish(); return; }
        SharedPreferences.Editor e = VakitVeri.sp(this).edit();
        boolean ac = "1".equals(u.getQueryParameter("ac"));
        e.putBoolean("acik", ac);
        String ilce = u.getQueryParameter("ilce");
        if (ilce != null && ilce.matches("\\d{1,7}")) {
            if (!ilce.equals(VakitVeri.sp(this).getString("ilce", ""))) e.putString("g", "{}").putLong("t", 0);
            e.putString("ilce", ilce);
        }
        String ad = u.getQueryParameter("ad");
        if (ad != null) e.putString("ad", ad.replaceAll("[^\\p{L}\\p{N} .,()'’/-]", "").replaceAll("(?s)^(.{60}).*", "$1"));
        e.commit();
        VakitVeri.ekleSikisik(this, u.getQueryParameter("g"));
        if (!ac) {
            VakitBildirim.guncelle(this);
            Toast.makeText(this, "Bildirim panelindeki vakitler kapatıldı", Toast.LENGTH_SHORT).show();
            finish(); return;
        }
        if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, IZIN);
            return;
        }
        devam();
    }

    @Override
    public void onRequestPermissionsResult(int k, String[] izinler, int[] sonuc) {
        if (k != IZIN) return;
        if (sonuc.length > 0 && sonuc[0] == PackageManager.PERMISSION_GRANTED) devam();
        else {
            Toast.makeText(this, "Bildirim izni verilmedi. Telefon ayarlarından el-Mihrâb için bildirimlere izin verin.", Toast.LENGTH_LONG).show();
            finish();
        }
    }

    private void devam() {
        VakitBildirim.guncelle(this);
        final android.content.Context ac = getApplicationContext();
        /* Bağlantıyı herhangi bir site de açabilir: gelen vakitler yalnız ilk gösterim içindir, hemen resmî kaynaktan yenilenir */
        new Thread(() -> { if (VakitVeri.indir(ac)) VakitBildirim.guncelle(ac); }).start();
        Toast.makeText(this, "Vakitler bildirim panelinde", Toast.LENGTH_SHORT).show();
        /* Vakit tam dakikasında yenilensin diye bir kez “Alarm ve hatırlatıcılar” izni istenir (Android 12+) */
        SharedPreferences p = VakitVeri.sp(this);
        if (Build.VERSION.SDK_INT >= 31 && !p.getBoolean("alarmSoruldu", false)) {
            AlarmManager am = (AlarmManager) getSystemService(ALARM_SERVICE);
            if (am != null && !am.canScheduleExactAlarms()) {
                p.edit().putBoolean("alarmSoruldu", true).apply();
                Toast.makeText(this, "Geri sayımın vakitte tam yenilenmesi için “Alarm ve hatırlatıcılar” iznini açın", Toast.LENGTH_LONG).show();
                try { startActivity(new Intent(Settings.ACTION_REQUEST_SCHEDULE_EXACT_ALARM, Uri.parse("package:" + getPackageName()))); } catch (Exception ignored) { }
            }
        }
        finish();
    }
}
