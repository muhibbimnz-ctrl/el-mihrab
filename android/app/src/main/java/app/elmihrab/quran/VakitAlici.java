package app.elmihrab.quran;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/** Vakit girince, telefon açılınca, saat/saat dilimi değişince ve uygulama güncellenince kalıcı bildirimi yeniler. */
public class VakitAlici extends BroadcastReceiver {
    @Override
    public void onReceive(Context c, Intent intent) {
        final Context ac = c.getApplicationContext();
        VakitBildirim.guncelle(ac);
        if (!VakitVeri.sp(ac).getBoolean("acik", false) || !VakitBildirim.tazelenmeli(ac)) return;
        final PendingResult pr = goAsync();
        new Thread(() -> {
            try { if (VakitVeri.indir(ac)) VakitBildirim.guncelle(ac); }
            finally { pr.finish(); }
        }).start();
    }
}
