package app.elmihrab.quran;

import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Typeface;
import android.net.Uri;
import android.os.Build;
import android.os.SystemClock;
import android.text.SpannableString;
import android.text.Spanned;
import android.text.style.StyleSpan;
import android.widget.RemoteViews;

import java.util.Calendar;

/** Bildirim panelinde sürekli duran vakit bildirimi (Ezan Vakti Pro'daki gibi): 6 vakit + sıradaki vakte geri sayım. */
final class VakitBildirim {
    static final String KANAL = "vakit_sabit";
    static final int ID = 7001;
    static final String EYLEM = "app.elmihrab.quran.VAKIT_YENILE";
    static final String ADRES = "https://muhibbimnz-ctrl.github.io/el-mihrab/?vakit";
    private static final int[] K = {R.id.k0, R.id.k1, R.id.k2, R.id.k3, R.id.k4, R.id.k5};
    private static final int[] A = {R.id.a0, R.id.a1, R.id.a2, R.id.a3, R.id.a4, R.id.a5};
    private static final int[] S = {R.id.s0, R.id.s1, R.id.s2, R.id.s3, R.id.s4, R.id.s5};

    private VakitBildirim() { }

    private static Calendar gun(int ek) {
        Calendar d = Calendar.getInstance();
        d.set(Calendar.HOUR_OF_DAY, 0); d.set(Calendar.MINUTE, 0); d.set(Calendar.SECOND, 0); d.set(Calendar.MILLISECOND, 0);
        d.add(Calendar.DAY_OF_MONTH, ek);
        return d;
    }

    private static CharSequence kalin(String s, boolean b) {
        if (!b) return s;
        SpannableString x = new SpannableString(s);
        x.setSpan(new StyleSpan(Typeface.BOLD), 0, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        return x;
    }

    static void kanal(Context c) {
        if (Build.VERSION.SDK_INT < 26) return;
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        if (nm.getNotificationChannel(KANAL) != null) return;
        NotificationChannel k = new NotificationChannel(KANAL, "Namaz vakitleri (sürekli)", NotificationManager.IMPORTANCE_LOW);
        k.setDescription("Bildirim panelinde bugünün vakitleri ve sıradaki vakte kalan süre");
        k.setShowBadge(false); k.enableVibration(false); k.setSound(null, null);
        nm.createNotificationChannel(k);
    }

    /** Veri gerekiyorsa (az gün kaldı / eski) arka planda indirir. */
    static boolean tazelenmeli(Context c) {
        SharedPreferences p = VakitVeri.sp(c);
        long t = p.getLong("t", 0);
        return VakitVeri.kalanGun(c) < 8 && System.currentTimeMillis() - t > 6 * 3600_000L
                || VakitVeri.vakitler(c, gun(0)) == null && System.currentTimeMillis() - t > 15 * 60_000L;
    }

    static void guncelle(Context c) {
        SharedPreferences p = VakitVeri.sp(c);
        NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
        if (!p.getBoolean("acik", false)) { nm.cancel(ID); alarm(c, 0); return; }
        kanal(c);
        String yer = p.getString("ad", "");
        Calendar bugun = gun(0);
        long[] T = VakitVeri.vakitler(c, bugun);
        long now = System.currentTimeMillis();

        Intent ac = new Intent(Intent.ACTION_VIEW, Uri.parse(ADRES), c, com.google.androidbrowserhelper.trusted.LauncherActivity.class)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        PendingIntent pi = PendingIntent.getActivity(c, 1, ac, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        Notification.Builder b = Build.VERSION.SDK_INT >= 26 ? new Notification.Builder(c, KANAL) : new Notification.Builder(c);
        b.setSmallIcon(R.drawable.ic_vakit).setColor(0xFF0B4A37).setOngoing(true).setOnlyAlertOnce(true)
                .setContentIntent(pi).setVisibility(Notification.VISIBILITY_PUBLIC).setCategory(Notification.CATEGORY_STATUS);
        if (Build.VERSION.SDK_INT < 26) b.setPriority(Notification.PRIORITY_LOW);

        if (T == null) {
            b.setContentTitle("Namaz vakitleri").setContentText("Vakitler güncelleniyor… Olmazsa el-Mihrâb’ı açın.").setShowWhen(false);
            nm.notify(ID, b.build());
            alarm(c, now + 30 * 60_000L);
            return;
        }
        int ni = -1;
        for (int i = 0; i < 6; i++) if (T[i] > now) { ni = i; break; }
        long hedef; int cur;
        if (ni < 0) {
            long[] Y = VakitVeri.vakitler(c, gun(1));
            hedef = Y != null ? Y[0] : T[0] + 86_400_000L; ni = 0; cur = 5;
        } else { hedef = T[ni]; cur = ni == 0 ? 5 : ni - 1; }

        RemoteViews kk = new RemoteViews(c.getPackageName(), R.layout.vakit_kucuk);
        RemoteViews bb = new RemoteViews(c.getPackageName(), R.layout.vakit_buyuk);
        for (int i = 0; i < 6; i++) {
            boolean sim = i == cur;
            for (RemoteViews rv : new RemoteViews[]{kk, bb}) {
                rv.setTextViewText(A[i], kalin(VakitVeri.AD[i], sim));
                rv.setTextViewText(S[i], kalin(VakitVeri.saat(c, bugun, i), sim));
                rv.setInt(K[i], "setBackgroundResource", sim ? R.drawable.vakit_secili : 0);
            }
        }
        String adNi = VakitVeri.AD[ni];
        bb.setTextViewText(R.id.baslik, adNi + " vaktine kalan");
        bb.setChronometer(R.id.kron, SystemClock.elapsedRealtime() + (hedef - now), null, true);
        bb.setChronometerCountDown(R.id.kron, true);
        bb.setTextViewText(R.id.yer, (yer.isEmpty() ? "" : yer + " · ") + "Diyanet vakitleri");

        b.setStyle(new Notification.DecoratedCustomViewStyle())
                .setCustomContentView(kk).setCustomBigContentView(bb)
                .setContentTitle(adNi + " vaktine kalan").setContentText(yer)
                .setSubText(adNi + (yer.isEmpty() ? "" : " · " + yer))
                .setShowWhen(true).setWhen(hedef).setUsesChronometer(true).setChronometerCountDown(true);
        nm.notify(ID, b.build());
        alarm(c, hedef + 1000);
    }

    /** Sıradaki vakit girince bildirimi yenilemek için alarm kurar (z = 0 ise iptal). */
    static void alarm(Context c, long z) {
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        Intent i = new Intent(c, VakitAlici.class).setAction(EYLEM);
        PendingIntent pi = PendingIntent.getBroadcast(c, 2, i, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        am.cancel(pi);
        if (z <= 0 || am == null) return;
        try {
            if (Build.VERSION.SDK_INT < 31 || am.canScheduleExactAlarms()) am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, z, pi);
            else am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, z, pi);
        } catch (SecurityException e) {
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, z, pi);
        }
    }
}
