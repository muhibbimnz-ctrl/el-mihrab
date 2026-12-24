package app.elmihrab.quran;

import android.content.Context;
import android.content.SharedPreferences;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.Calendar;
import java.util.Iterator;
import java.util.Locale;

/** Diyanet ilçe vakitlerini telefonda saklar (kalıcı bildirim için). Vakitlere dokunulmaz: Diyanet ne yayımladıysa o. */
final class VakitVeri {
    static final String P = "vakit";
    static final String[] AD = {"İmsak", "Güneş", "Öğle", "İkindi", "Akşam", "Yatsı"};
    private static final String[] KAYNAK = {
            "https://el-mihrab.com/api/namaz/vakitler/",
            "https://ezanvakti.emushaf.net/vakitler/"
    };

    private VakitVeri() { }

    static SharedPreferences sp(Context c) { return c.getSharedPreferences(P, Context.MODE_PRIVATE); }

    static String gunKey(Calendar d) {
        return String.format(Locale.ROOT, "%04d%02d%02d", d.get(Calendar.YEAR), d.get(Calendar.MONTH) + 1, d.get(Calendar.DAY_OF_MONTH));
    }

    static JSONObject gunler(Context c) {
        try { return new JSONObject(sp(c).getString("g", "{}")); } catch (Exception e) { return new JSONObject(); }
    }

    /** Web'den gelen sıkıştırılmış biçim: "YYYYMMDD" + 6 × "HHMM", virgülle ayrılmış günler. */
    static int ekleSikisik(Context c, String s) {
        if (s == null || s.isEmpty()) return 0;
        JSONObject g = gunler(c);
        int n = 0;
        for (String p : s.split(",")) {
            if (!p.matches("\\d{32}")) continue;
            JSONArray a = new JSONArray();
            boolean gecerli = true;
            for (int i = 0; i < 6; i++) { String h = p.substring(8 + i * 4, 12 + i * 4); if (!h.matches("([01]\\d|2[0-3])[0-5]\\d")) gecerli = false; a.put(h.substring(0, 2) + ":" + h.substring(2)); }
            if (!gecerli) continue;
            try { g.put(p.substring(0, 8), a); n++; } catch (Exception ignored) { }
        }
        kaydet(c, g);
        return n;
    }

    private static void kaydet(Context c, JSONObject g) {
        String bugun = gunKey(Calendar.getInstance());
        JSONObject y = new JSONObject();
        Iterator<String> it = g.keys();
        while (it.hasNext()) {
            String k = it.next();
            if (k.compareTo(bugun) >= 0) { try { y.put(k, g.get(k)); } catch (Exception ignored) { } }
        }
        sp(c).edit().putString("g", y.toString()).apply();
    }

    static int kalanGun(Context c) { return gunler(c).length(); }

    /** İnternetten indirir (ağ işlemi: ana iş parçacığında çağırma). */
    static boolean indir(Context c) {
        String ilce = sp(c).getString("ilce", "");
        if (!ilce.matches("\\d{1,7}")) return false;
        for (String k : KAYNAK) {
            HttpURLConnection h = null;
            try {
                h = (HttpURLConnection) new URL(k + ilce).openConnection();
                h.setConnectTimeout(12000); h.setReadTimeout(15000);
                h.setRequestProperty("Accept", "application/json");
                if (h.getResponseCode() != 200) continue;
                StringBuilder sb = new StringBuilder();
                try (BufferedReader r = new BufferedReader(new InputStreamReader(h.getInputStream(), "UTF-8"))) {
                    String l; while ((l = r.readLine()) != null) sb.append(l);
                }
                JSONArray J = new JSONArray(sb.toString());
                JSONObject g = new JSONObject(); /* bağlantıyla gelmiş vakitler kalmasın: yalnız kaynaktan inen günler */
                int n = 0;
                for (int i = 0; i < J.length(); i++) {
                    JSONObject o = J.getJSONObject(i);
                    String t = o.optString("MiladiTarihKisa", "");
                    java.util.regex.Matcher m = java.util.regex.Pattern.compile("(\\d{1,2})\\.(\\d{1,2})\\.(\\d{4})").matcher(t);
                    if (!m.find()) continue;
                    String key = String.format(Locale.ROOT, "%s%02d%02d", m.group(3), Integer.parseInt(m.group(2)), Integer.parseInt(m.group(1)));
                    String[] f = {"Imsak", "Gunes", "Ogle", "Ikindi", "Aksam", "Yatsi"};
                    JSONArray a = new JSONArray();
                    boolean tamam = true;
                    for (String x : f) { String v = o.optString(x, "").trim(); if (!v.matches("\\d{1,2}:\\d{2}")) tamam = false; a.put(v); }
                    if (tamam) { g.put(key, a); n++; }
                }
                if (n == 0) continue;
                kaydet(c, g);
                sp(c).edit().putLong("t", System.currentTimeMillis()).apply();
                return true;
            } catch (Exception ignored) {
            } finally { if (h != null) h.disconnect(); }
        }
        return false;
    }

    /** Verilen günün 6 vakti (epoch ms) ya da null. */
    static long[] vakitler(Context c, Calendar gun) {
        JSONArray a = gunler(c).optJSONArray(gunKey(gun));
        if (a == null || a.length() < 6) return null;
        long[] r = new long[6];
        for (int i = 0; i < 6; i++) {
            String[] s = a.optString(i, "").split(":");
            if (s.length < 2) return null;
            Calendar z = (Calendar) gun.clone();
            z.set(Calendar.HOUR_OF_DAY, Integer.parseInt(s[0].trim()));
            z.set(Calendar.MINUTE, Integer.parseInt(s[1].trim()));
            z.set(Calendar.SECOND, 0); z.set(Calendar.MILLISECOND, 0);
            r[i] = z.getTimeInMillis();
        }
        return r;
    }

    static String saat(Context c, Calendar gun, int i) {
        JSONArray a = gunler(c).optJSONArray(gunKey(gun));
        return a == null ? "--:--" : a.optString(i, "--:--");
    }
}
