# Villas Search API Example Script

## Introduction

`api_villas_search_example.py` is a practical command-line example that shows how to connect to the BaliProperty Villas Search API using Python.

This script is useful for end users and integrators who want to:
- stay tuned with the latest updates of Bali's Villa properties.

## What the script does

The script sends an HTTP `GET` request to:

`https://bbq.estate/api/villas/search/`


## Output behavior

On success, the script prints:
1. Final request URL (including query string),
2. HTTP status code,
3. Parsed JSON response (pretty-printed).

If JSON parsing is not possible, it prints raw response text.

If the server returns an error status (for example `401`, `403`, `500`), the script still prints the response body and then exits with a non-zero code.

Example of the response - see below.
 

## Input parameters

### Required (one of the two methods)

- `--api-key`  
  API key used for Bearer authentication.

OR

- Environment variable `VILLA_API_KEY`  
  Used automatically when `--api-key` is not passed.

### Optional

- `--q`  
  Free-text search query.

- `--area`  
  Area/district filter.

- `--currency` (default: `usd`)  
  Currency code for price filters.

- `--price-min`  
  Minimum price filter (integer).

- `--price-max`  
  Maximum price filter (integer).


## Usage examples

### 1) Minimal request with direct API key

```bash
python scripts/api_villas_search_example.py --api-key "YOUR_API_KEY"
```

### 2) Request with filters

```bash
python scripts/api_villas_search_example.py \
  --api-key "YOUR_API_KEY" \
  --area "Canggu" \
  --q "ocean view" \
  --currency usd \
  --price-min 100000 \
  --price-max 500000
```

### 3) Use environment variable for API key

```bash
export VILLA_API_KEY="YOUR_API_KEY"
python scripts/api_villas_search_example.py --area "Ubud"
```

### 4) Custom domain

```bash
python scripts/api_villas_search_example.py \
  --base-url "https://your-real-domain.com" \
  --api-key "YOUR_API_KEY"
```

## Quick troubleshooting

- `API key is required`  
  Pass `--api-key` or set `VILLA_API_KEY`.

- `401/403` response  
  Check key validity, key permissions, and authorization header format.

- Timeout or connection failure  
  Verify domain accessibility, network routing, and SSL configuration.


## Example of the response

```json
GET https://bbq.estate/en/api/villas/search/?currency=usd
Status: 200
{
  "count": 1057,
  "next": "https://bbq.estate/en/api/villas/search/?currency=usd&limit=15&offset=15",
  "previous": null,
  "results": [
    {
      "slug": "villa-in-bali-none-proyek-pengembangan-vila-yang-masih-dalam-tahap-pe-7445679694812979201",
      "snowflake_id": "7445679694812979201",
      "title": "2 Kamar Tidur | Canggu",
      "description": "Proyek pengembangan vila yang masih dalam tahap perencanaan ini menawarkan konsep hunian bergaya Mediterania yang mewah, dirancang untuk pembeli yang mencari gaya hidup nyaman maupun investor. Terletak di area yang tenang namun terhubung dengan baik, proyek ini menggabungkan arsitektur yang elegan, tata ruang yang luas, dan potensi sewa yang tinggi.\r\n\r\n\r\nDengan konfigurasi dua dan empat kamar tidur yang tersedia, vila-vila ini dirancang dengan cermat dengan ruang tamu terbuka, kolam renang pribadi, dan sentuhan akhir berkualitas, sehingga cocok untuk penggunaan pribadi atau investasi sewa yang menguntungkan. Penyelesaian dijadwalkan pada kuartal keempat tahun 2026.\r\n\r\n\r\n\r\nPoin-Poin Penting\r\nStatus Properti: Belum Direncanakan\r\nKepemilikan: Hak Sewa 25 + 25 Tahun\r\nKamar tidur: 2 dan 4\r\nKamar Mandi: 2 (2 Kamar Tidur) | 4 (4 Kamar Tidur)\r\nGarasi: 1 Mobil\r\nLuas Tanah: 172–223 m2\r\nLuas Bangunan: 174,5 m2\r\nArea: Canggu\r\nPerabotan: Dilengkapi Perabotan Lengkap\r\nTanggal Penyelesaian: Kuartal ke-4 2026\r\nDeposit: 10%\r\nProyeksi ROI: Hingga 19%\r\nFitur\r\n• Arsitektur bergaya Mediterania dengan kenyamanan modern\r\n• Furnitur lengkap termasuk perlengkapan\r\n• Konfigurasi 2 dan 4 kamar tidur\r\n• Kolam renang pribadi\r\n• Beberapa teras dan tata letak yang luas\r\n• Material alami dan palet interior yang hangat\r\n• Garasi untuk satu mobil\r\n• Dirancang untuk kinerja sewa yang tinggi",
      "description_ai_en": "",
      "description_ai_id": "",
      "property_type": "Villa",
      "ownership_type": "Leasehold",
      "for_sale_or_rent": null,
      "living_or_commercial": null,
      "district": null,
      "sub_district": null,
      "district_obj": {
        "slug": "canggu",
        "name": "Canggu",
        "is_top": true
      },
      "company": {
        "slug": "unicorn-property_7441887045886656513",
        "name": "unicorn property"
      },
      "image": "https://bbq.estate/media/property_main_images/154534_CnPefpn.jpg",
      "image_url_field": "https://bbq.estate/media/property_main_images/154534_CnPefpn.jpg",
      "image_preview": "https://bbq.estate/media/property_main_images_preview/154534_CnPefpn.jpg_200x200.jpg",
      "image_preview_url": "https://bbq.estate/media/property_main_images_preview/154534_CnPefpn.jpg_200x200.jpg",
      "maps_iframe_link": "Canggu",
      "youtube_video_link": null,
      "base_currency": "IDR",
      "price_usd": 324592,
      "price_idr": 5514877500,
      "price_aud": 470658,
      "price_sgd": 418723,
      "price_eur": 281096,
      "price_gbp": 245391,
      "price_hkd": 2544799,
      "price_cny": 2236437,
      "price_cad": 451182,
      "price_myr": 1311350,
      "price_nzd": 568035,
      "price_aed": 1191251,
      "price_thb": 10601164,
      "price_twd": 10383688,
      "price_php": 19644288,
      "price_jpy": 51749651,
      "price_inr": 30274666,
      "price_vnd": 8512202483,
      "price_rub": 26051728,
      "property_square": 174,
      "land_square": 223,
      "total_square": null,
      "floor_number": 2,
      "year_of_building": 2026,
      "number_of_bedrooms": 2,
      "number_of_bathrooms": 2,
      "number_of_lease_years": 25,
      "roi": 14.2058,
      "time_to_roi": 10.0,
      "created_at": "2026-04-03T03:52:53.283478Z"
    },
    {
            ...
    }
}
```

More data at: https://bbq.estate/
