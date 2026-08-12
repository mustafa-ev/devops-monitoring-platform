import psutil
import platform
import json
from datetime import datetime

def sistem_bilgilerini_al():
    veri = {
        "tarih": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "isletim_sistemi": platform.system(),
        "isletim_surumu": platform.release(),
        "cpu_kullanim_yuzde": psutil.cpu_percent(interval=1),
        "ram_toplam_gb": round(psutil.virtual_memory().total / (1024**3), 2),
        "ram_kullanilan_gb": round(psutil.virtual_memory().used / (1024**3), 2),
        "ram_kullanim_yuzde": psutil.virtual_memory().percent
    }
    return veri

if __name__ == "__main__":
    rapor_verisi = sistem_bilgilerini_al()
    
    # Raporu kaydediyoruz
    with open('sistem_raporu.json', 'w', encoding='utf-8') as f:
        json.dump(rapor_verisi, f, ensure_ascii=False, indent=4)
        
    print("Sistem envanter raporu başarıyla oluşturuldu.")