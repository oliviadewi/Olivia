import json

data = [
    { "nama": "Andi Saputra",  "nilai": 90 },
    { "nama": "Budi Santoso",  "nilai": 85 },
    { "nama": "Citra Dewi",    "nilai": 77 },
    { "nama": "Dian Pratama",  "nilai": 70 },
    { "nama": "Eko Wahyudi",   "nilai": 88 },
]

def hitung_mean(data):
    values = [item["nilai"] for item in data]
    total  = sum(values)
    mean   = total / len(values)

    return {
        "fungsi"   : "Mean (Rata-rata)",
        "count"    : len(values),
        "total"    : total,
        "mean"     : round(mean, 2)
    }

hasil = hitung_mean(data)

print("=" * 35)
print("   HASIL EDA - MEAN (RATA-RATA)")
print("=" * 35)
for key, value in hasil.items():
    print(f"  {key:<10} : {value}")
print("=" * 35)

print("\nJSON Response:")
print(json.dumps(hasil, indent=2))