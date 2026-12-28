package app.elmihrab.quran;

import android.app.Activity;
import android.content.Intent;
import android.content.pm.ShortcutInfo;
import android.content.pm.ShortcutManager;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.drawable.Icon;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.widget.Toast;

/** Bölüm sayfasındaki "Ana ekrana ekle" düğmesi buraya şu bağlantıyla gelir:
 *  intent://kisayol?b=medrese#Intent;scheme=elmihrab;package=app.elmihrab.quran;end
 *  Görünmez; ShortcutManager.requestPinShortcut ile bölümü kendi adı ve ikonuyla ana ekrana ekletir ve kapanır.
 *  Ana ekrandaki kısayol, LauncherActivity'yi bölümün adresiyle (…?k=ana) açar; TWA o sayfayı doğrudan açar. */
public class KisayolActivity extends Activity {
    static final String SITE = "https://el-mihrab.com/";

    /** b → { sayfa, kısa ad, uzun ad, ikon (tam zemin, 108dp), kimlik } */
    private static Object[] bolum(String b) {
        if ("medrese".equals(b))
            return new Object[]{"medrese.html?k=ana", R.string.ksMedrese, R.string.ksMedreseUzun, R.drawable.ks_medrese_zemin};
        if ("diraset".equals(b))
            return new Object[]{"diraset.html?k=ana", R.string.ksDiraset, R.string.ksDirasetUzun, R.drawable.ks_diraset_zemin};
        if ("kadem".equals(b))
            return new Object[]{"kadem.html?k=ana", R.string.ksKadem, R.string.ksKademUzun, R.drawable.ks_kadem_zemin};
        if ("diller".equals(b))
            return new Object[]{"diller.html?k=ana", R.string.ksDiller, R.string.ksDillerUzun, R.drawable.ks_diller_zemin};
        if ("namaz".equals(b))
            return new Object[]{"?k=ana&b=namaz#namaz", R.string.ksNamaz, R.string.ksNamazUzun, R.drawable.ks_namaz_zemin};
        if ("ihtisas".equals(b))
            return new Object[]{"ihtisas.html?k=ana", R.string.ksIhtisas, R.string.ksIhtisasUzun, R.drawable.ks_ihtisas_zemin};
        if ("dinle".equals(b))
            return new Object[]{"dinle.html?k=ana", R.string.ksDinle, R.string.ksDinleUzun, R.drawable.ks_dinle_zemin};
        if ("sesli".equals(b))
            return new Object[]{"sesli.html?k=ana", R.string.ksSesli, R.string.ksSesliUzun, R.drawable.ks_sesli_zemin};
        return null;
    }

    @Override
    protected void onCreate(Bundle s) {
        super.onCreate(s);
        try { calis(); } catch (Exception e) {
            Toast.makeText(this, "Kısayol eklenemedi. Uzun basma menüsünden açabilirsiniz.", Toast.LENGTH_LONG).show();
        }
        finish();
    }

    private void calis() {
        Uri u = getIntent() != null ? getIntent().getData() : null;
        // kisayol2: 1.0.31 sonrasında eklenen bölümler (dinle, sesli); eski sürümde açılmaz, site "güncelleyin" der
        if (u == null || !("kisayol".equals(u.getHost()) || "kisayol2".equals(u.getHost()))) return;
        String b = u.getQueryParameter("b");
        Object[] d = bolum(b);
        if (d == null) return;
        String ad = getString((Integer) d[1]);
        if (Build.VERSION.SDK_INT < 26) {
            Toast.makeText(this, "Bu özellik Android 8 ve sonrasında var. el-Mihrâb ikonuna uzun basarak " + "bu bölümü açabilirsiniz.", Toast.LENGTH_LONG).show();
            return;
        }
        ShortcutManager sm = getSystemService(ShortcutManager.class);
        if (sm == null || !sm.isRequestPinShortcutSupported()) {
            Toast.makeText(this, "Telefonunuzun ana ekranı kısayol eklemeyi desteklemiyor. el-Mihrâb ikonuna uzun basarak " + "bu bölümü açabilirsiniz.", Toast.LENGTH_LONG).show();
            return;
        }
        String id = "ana_" + b;
        for (ShortcutInfo k : sm.getPinnedShortcuts()) {
            if (id.equals(k.getId()) && k.isEnabled()) {
                Toast.makeText(this, ad + " zaten ana ekranda", Toast.LENGTH_SHORT).show();
                return;
            }
        }
        Intent ac = new Intent(Intent.ACTION_VIEW, Uri.parse(SITE + d[0]));
        ac.setClassName(getPackageName(), "com.google.androidbrowserhelper.trusted.LauncherActivity");
        ac.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TASK);
        Bitmap bmp = BitmapFactory.decodeResource(getResources(), (Integer) d[3]);
        ShortcutInfo k = new ShortcutInfo.Builder(this, id)
                .setShortLabel(ad)
                .setLongLabel(getString((Integer) d[2]))
                .setIcon(Icon.createWithAdaptiveBitmap(bmp))
                .setIntent(ac)
                .build();
        sm.requestPinShortcut(k, null);
    }
}
