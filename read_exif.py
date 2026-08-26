from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
import pillow_heif

pillow_heif.register_heif_opener()


def extract_exif(image_path):
    """Bir fotoğraftan temiz, seçilmiş EXIF verisi çıkarır."""
    image = Image.open(image_path)
    exif_data = image.getexif()

    result = {}

    if not exif_data:
        return result  

    ana = {TAGS.get(k, k): v for k, v in exif_data.items()}
    result["camera_make"] = ana.get("Make", "")
    result["camera_model"] = ana.get("Model", "")

    exif_ifd = exif_data.get_ifd(0x8769)
    ayarlar = {TAGS.get(k, k): v for k, v in exif_ifd.items()}

    result["lens"] = ayarlar.get("LensModel", "")

    fnumber = ayarlar.get("FNumber")
    if fnumber:
        result["aperture"] = f"f/{fnumber}"

    exposure = ayarlar.get("ExposureTime")
    if exposure:
        if exposure < 1:
            result["shutter_speed"] = f"1/{round(1 / exposure)}"
        else:
            result["shutter_speed"] = str(exposure)

    iso = ayarlar.get("ISOSpeedRatings")
    if iso:
        result["iso"] = iso

    result["taken_at"] = ayarlar.get("DateTimeOriginal", "")

    gps_ifd = exif_data.get_ifd(0x8825)
    if gps_ifd:
        gps = {GPSTAGS.get(k, k): v for k, v in gps_ifd.items()}

        def dms_to_decimal(dms, ref):
            derece = dms[0] + dms[1] / 60 + dms[2] / 3600
            if ref in ["S", "W"]:
                derece = -derece
            return derece

        if "GPSLatitude" in gps and "GPSLongitude" in gps:
            result["latitude"] = dms_to_decimal(
                gps["GPSLatitude"], gps.get("GPSLatitudeRef", "N")
            )
            result["longitude"] = dms_to_decimal(
                gps["GPSLongitude"], gps.get("GPSLongitudeRef", "E")
            )

    return result

veri = extract_exif("IMG_2027.HEIC")
print("--- Temiz EXIF Verisi ---")
for anahtar, deger in veri.items():
    print(f"{anahtar}: {deger}")