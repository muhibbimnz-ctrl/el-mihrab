# YouTube sesli kitap rafı (9. tur): oynatma listesi -> (raflar, Türkçe ad, müellif, dil)
# Ses YouTube'dan değil, uygulama içindeki YouTube oynatıcısından çalınır (YouTube kuralları).
M = {
 # --- Hadis ---
 'PLWzzF688g_niAOdymoWp0k8L1HuKjcM4S': ('hadis', "el-Müsned (okuma)", 'الإمام أحمد بن حنبل', 'ar'),
 'PLWzzF688g_niBTBr1n2jXjF4Xzd36edNy': ('hadis', "Sünen-i Dârimî (Arapça okuma)", 'الإمام الدارمي', 'ar'),
 'PLBOng7CIGmToksN9fJXi5IIs2SECUa_qO': ('hadis', "el-Cem‘ beyne's-Sahîhayn (Abdülhak el-İşbîlî)", 'عبد الحق الإشبيلي', 'ar'),
 'PLBOng7CIGmTpsgJgmntjWofSKBYsGy_Ew': ('hadis', "Tehzîbü Süneni Ebî Dâvûd", 'ابن قيم الجوزية', 'ar'),
 # --- Siyer ---
 'PLBOng7CIGmToFOokIAqNh7VIAO81yMytI': ('siyer', "eş-Şifâ bi-Ta‘rîfi Hukûki'l-Mustafâ", 'القاضي عياض', 'ar'),
 'PLBOng7CIGmTqivHjHloEvxK9wb0kRaUbW': ('siyer', "Tuhfetü'l-Envâr (şemâil nazmı)", 'المولى عبد الحفيظ العلوي', 'ar'),
 'PLBOng7CIGmToK0cLICa3fL9fv6APERFxw': ('siyer', "Sıfatü's-Safve", 'ابن الجوزي', 'ar'),
 'PLwATx8yAxrL4VCGxXiO6TKKqfJjfSOOHH': ('siyer', "Mukaddime", 'ابن خلدون', 'ar'),
 # --- Tefsir ve Kur'an ilimleri ---
 'PLBOng7CIGmToiaJSemFcYjqHo1buooMTa': ('tefsir', "el-Muharrerü'l-Vecîz (seçme)", 'ابن عطية', 'ar'),
 'PLBOng7CIGmTqvrH4Xw60tQvQNDcfpFYPm': ('tefsir', "Mecâzü'l-Kur'ân", 'أبو عبيدة معمر بن المثنى', 'ar'),
 'PLBOng7CIGmTpUVNyVnAA-WgC67W0w4t2K': ('tefsir', "Garîbü'l-Kur'ân", 'أبو بكر السجستاني', 'ar'),
 'PLBOng7CIGmTqSxt5xRqrCIb9RBYLXb4s2': ('tefsir', "et-Tibyân fî Eymâni'l-Kur'ân", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTr1NZdyXyHB6zaP0wsBMyix': ('tecvid', "et-Teysîr fi'l-Kırââti's-Seb‘", 'أبو عمرو الداني', 'ar'),
 'PLBOng7CIGmToPXoz_amFdl3ikSHvfDsbo': ('tecvid', "Tahbîrü't-Teysîr", 'ابن الجزري', 'ar'),
 'PLBOng7CIGmTovIvo1NDhBQ9qToBeoSqsj': ('tecvid', "Ahlâku Hameleti'l-Kur'ân", 'أبو بكر الآجري', 'ar'),
 # --- Fıkıh / usûl ---
 'PLBOng7CIGmTo_gV414jcaDRFDHicItacf': ('fikih', "Mülteka'l-Ebhur (Hanefî)", 'إبراهيم الحلبي', 'ar'),
 'PLBOng7CIGmTrLstqY10abnhNfX6ZHK3b2': ('fikih', "Minhâcü't-Tâlibîn (Şâfiî)", 'الإمام النووي', 'ar'),
 'PLWzzF688g_nhKuD6wOwQIxayLlDq_VN5L': ('fikih', "er-Ravzü'l-Mürbi‘ (Hanbelî)", 'منصور البهوتي', 'ar'),
 'PLBOng7CIGmTr6sDWGXC3NTW9h_mLl9QOf': ('fikih', "Tuhfetü'l-Mevdûd bi-Ahkâmi'l-Mevlûd", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTqo5mXwTjf6AEJ0HcufVcuC': ('fikih', "Kitâbü's-Salât", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTr-_sOn6oVmdUhb1XbPcREJ': ('fikih', "el-Furûsiyye", 'ابن قيم الجوزية', 'ar'),
 'PLNvXy9bR59R9kwHSDHDzO0svOZlSWSOjs': ('usul', "er-Risâle", 'الإمام الشافعي', 'ar'),
 'PLBOng7CIGmTq4Ng34aYDYGLNaTfAoRz9-': ('usul', "İ‘lâmü'l-Muvakkıîn", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmToILBpt3_W1hmUe-t39Tfcn': ('usul', "el-Kevkebü's-Sâtı‘ (Cem‘u'l-Cevâmi‘ nazmı)", 'جلال الدين السيوطي', 'ar'),
 # --- Akaid ---
 'PLBOng7CIGmTpVGGEpr9RQrRjDgnLta7Tx': ('akaid', "el-İbânetü's-Suğrâ", 'ابن بطة العكبري', 'ar'),
 'PLBOng7CIGmTpvvcRFKTCBeYmDIYzrQSqr': ('akaid', "Halku Ef‘âli'l-İbâd", 'الإمام البخاري', 'ar'),
 'PLk44dUp36v3VEsheja_9GMZJ5J-jPuhVQ': ('akaid', "el-İ‘tikâd", 'صاعد بن محمد النيسابوري', 'ar'),
 'PLBOng7CIGmTowFS4BVBu2raFdsiaQ1-Of': ('akaid', "İktizâu's-Sırâti'l-Müstakîm", 'ابن تيمية', 'ar'),
 'PLBOng7CIGmTqyl_L_vb_v8vBwLcztYfJU': ('akaid', "el-İstikâme", 'ابن تيمية', 'ar'),
 'PLBOng7CIGmTokpE9tIbms2SbPjVLeGy3Y': ('akaid', "en-Nübüvvât", 'ابن تيمية', 'ar'),
 'PLBOng7CIGmTqtKaV8wk9h3M_3NFBR5ETy': ('akaid', "er-Risâletü's-Safediyye", 'ابن تيمية', 'ar'),
 # --- Ahlak / tasavvuf ---
 'PLBOng7CIGmTr7QubIapYrhTd7caBfGCwR': ('ahlak', "Medâricü's-Sâlikîn", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTrw9L9D5wN2imTicVGOWsx-': ('ahlak', "Kitâbü'r-Rûh", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTq7tDGfBWYjKkx1-PozHOYC': ('ahlak', "Hâdi'l-Ervâh ilâ Bilâdi'l-Efrâh", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTqBt5saJUWBcyeuw0WAYCdB': ('ahlak', "Miftâhu Dâri's-Saâde", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTqrnuJPxFzLfF6kO9gotCe5': ('ahlak', "Celâü'l-Efhâm (salavât)", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTpASl5XnmzAJmicjfJyG6O-': ('ahlak', "Ravzatü'l-Muhibbîn", 'ابن قيم الجوزية', 'ar'),
 'PLBOng7CIGmTpUiBm4LG1miMdo_5e6ZpV5': ('ahlak', "İğâsetü'l-Lehfân", 'ابن قيم الجوزية', 'ar'),
 'PLlaVAVoP1AnKt_0wYtCDGigca77sLpmmZ': ('ahlak', "İhyâu Ulûmi'd-Dîn", 'أبو حامد الغزالي', 'ar'),
 'PLlaVAVoP1AnI_YyjlaiqtaL2MFxE2glVm': ('ahlak', "Bidâyetü'l-Hidâye", 'أبو حامد الغزالي', 'ar'),
 'PLbbQeV1NR8-WOXUP3eyf6r2wV_R5wHvUc': ('ahlak', "Gazzâlî'den risâleler (Eyyühe'l-veled, İhyâ bölümleri)", 'أبو حامد الغزالي', 'ar'),
 'PLlaVAVoP1AnI6kpGmzhGndrBjgwQEMYB4': ('ahlak', "Bahrü'd-Dümû‘", 'ابن الجوزي', 'ar'),
 'PLlaVAVoP1AnIB6jplmEvFDUdSGEIhweEL': ('ahlak', "et-Tezkire fi'l-Va‘z", 'ابن الجوزي', 'ar'),
 'PLlaVAVoP1AnIMOlPgGQLTd0ga201UWVXr': ('ahlak', "Bustânü'l-Vâizîn ve Riyâzü's-Sâmiîn", 'ابن الجوزي', 'ar'),
 'PLlaVAVoP1AnK9m0HnIuON-kEXG9bTpN64': ('ahlak', "et-Tevvâbîn", 'ابن قدامة المقدسي', 'ar'),
 'PLBOng7CIGmTpvrPGdDMIZGuwUf3AETsHt': ('ahlak', "Ahlâku'l-Ulemâ", 'أبو بكر الآجري', 'ar'),
 'PLbbQeV1NR8-WLMShhTqyQBCUM72sZS-0W': ('ahlak', "Tehzîbü'l-Ahlâk", 'ابن مسكويه', 'ar'),
 # --- Arapça edebiyat / lügat ---
 'PLbbQeV1NR8-Xb0v-awk1-13hscjv_VEhT': ('arapca', "el-İşârâtü'l-İlâhiyye", 'أبو حيان التوحيدي', 'ar'),
 'PLBOng7CIGmTrajMHYrdEtVFNgZuJAHc7z': ('nahiv', "el-Müfred el-Alem fî Resmi'l-Kalem (imlâ)", 'السيد أحمد الهاشمي', 'ar'),
 # --- Türkçe (Diyanet Dijital) ---
 # --- Türkçe (klasik tercümeler) ---
 # --- Farsça ---
 'PLY0ULVb-n8fRx2w22RPMvIdmzfG4K9S0J': ('farsca', "Mesnevî — 1. defter (Farsça)", 'مولانا جلال‌الدین رومی', 'fa'),
 'PLnxoy70whE7pMESveF6qvUABQfnG3PDDC': ('farsca', "Bostân (Farsça)", 'سعدی شیرازی', 'fa'),
 'PLGy_C44FzgZXoW6cFEWvKGzDQ1sHXSPO7': ('farsca', "Gülistân (Farsça)", 'سعدی شیرازی', 'fa'),
}
