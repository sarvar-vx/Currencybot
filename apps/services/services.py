import httpx


CBU_API = "https://cbu.uz/oz/arkhiv-kursov-valyut/json/"
FRANKFURTER_API = "https://api.frankfurter.app/latest"
CBU_ONLY = {"UZS", "RUB"}


async def get_cbu_rates() -> dict | None:
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(CBU_API, timeout=10)
            data = response.json()
            return {item["Ccy"]: float(item["Rate"]) for item in data}
        except Exception:
            return None


async def get_rate(from_currency: str, to_currency: str, amount: float) -> float | None:
    if from_currency in CBU_ONLY or to_currency in CBU_ONLY:
        rates = await get_cbu_rates()
        if rates is None:
            return None

        if from_currency == "UZS":
            from_in_uzs = 1.0
        else:
            if from_currency not in rates:
                return None
            from_in_uzs = rates[from_currency]

        if to_currency == "UZS":
            to_in_uzs = 1.0
        else:
            if to_currency not in rates:
                return None
            to_in_uzs = rates[to_currency]

        return round(amount * from_in_uzs / to_in_uzs, 4)

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                FRANKFURTER_API,
                params={"from": from_currency, "to": to_currency},
                timeout=10,
            )
            data = response.json()
            rate = data["rates"][to_currency]
            return round(rate * amount, 2)
        except Exception:
            return None