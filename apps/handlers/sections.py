from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardRemove
from apps.buttons.reply import main_menu
from apps.states.state import Form
from aiogram.fsm.context import FSMContext
from apps.services.services import get_rate

section_router = Router()


# Start handler
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        text=(
            "🌟 <b>Xush kelibsiz!</b>\n\n"
            "Bu bot sizga valyuta convertatsiyasida yordam beradi.\n"
            "Quyidagi menyudan foydalaning 👇"
        ),
        reply_markup=main_menu(),
        parse_mode="HTML"
    )

# Corrency Convert
# ----------------------------------------------------------------------------------------------------------------------

@section_router.message(F.text == "💵 💶 Valyuta konvertatsiya")
async def first_currency_handler(message: Message, state: FSMContext) -> None:
    await message.answer(
        text=(
            "💶 <b>1-Valyuta</b>\n\n"
            "O'z valyutangizni kiriting:\n"
            "<i>Masalan: UZS, USD, EUR</i>"
        ),
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="HTML",
    )
    await state.set_state(Form.waiting_first_currency)


@section_router.message(Form.waiting_first_currency)
async def second_currency_handler(message: Message, state: FSMContext) -> None:
    currency = message.text.strip().upper()
    if not currency.isalpha() or len(currency) != 3:
        await message.answer("❌ Noto'g'ri format! Masalan: <code>UZS</code>", parse_mode="HTML")
        return
    await state.update_data(first_currency=currency)
    await message.answer(
        text=(
            "💶 <b>2-Valyuta</b>\n\n"
            "Ikkinchi valyutani kiriting:\n"
            "<i>Masalan: USD, EUR, RUB</i>"
        ),
        parse_mode="HTML",
    )
    await state.set_state(Form.waiting_second_currency)


@section_router.message(Form.waiting_second_currency)
async def currency_amount_handler(message: Message, state: FSMContext) -> None:
    currency = message.text.strip().upper()
    if not currency.isalpha() or len(currency) != 3:
        await message.answer("❌ Noto'g'ri format! Masalan: <code>USD</code>", parse_mode="HTML")
        return
    await state.update_data(second_currency=currency)
    await message.answer(
        text=(
            "<b>💰 Summa</b>\n\n"
            "Summani kiriting:\n"
            "<i>Masalan: 10000</i>"
        ),
        parse_mode="HTML",
    )
    await state.set_state(Form.waiting_current_amount)


@section_router.message(Form.waiting_current_amount)
async def result_handler(message: Message, state: FSMContext) -> None:
    try:
        amount = float(message.text.strip().replace(",", "."))
    except ValueError:
        await message.answer("❌ Summa son bo'lishi kerak! Masalan: <code>10000</code>", parse_mode="HTML")
        return
    data = await state.get_data()
    first_currency = data["first_currency"]
    second_currency = data["second_currency"]
    await message.answer("⏳ Kurs hisoblanmoqda...")
    result = await get_rate(first_currency, second_currency, amount)
    if result is None:
        await message.answer(
            "❌ Xatolik! Valyuta kodi noto'g'ri yoki server ishlamayapti.\n"
            "Qaytadan urinib ko'ring: /start",
            parse_mode="HTML",
        )
        await state.clear()
        return
    await message.answer(
        text=(
            f"✅ <b>Natija:</b>\n\n"
            f"<code>{amount} {first_currency}</code>  →  <b>{result} {second_currency}</b>\n\n"
            f"📡 <i>Manba: frankfurter.app</i>"
        ),
        reply_markup=main_menu(),
        parse_mode="HTML",
    )
    await state.clear()

# About bot
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(F.text == "ℹ️ Bot haqida")
async def about_bot_handler(message: Message) -> None:
    await message.answer(
        text=(
            "🤖 <b>Bot haqida</b>\n\n"
            "📌 <b>Nomi:</b> Valyuta Konvertori\n"
            "👨‍💻 <b>Dasturchi:</b> Sarvar\n"
            "🛠 <b>Texnologiyalar:</b> Python, Aiogram, HTTPX\n\n"
            "📋 <b>Imkoniyatlari:</b>\n"
            "• Valyutalarni real vaqtda konvertatsiya\n"
            "• 30+ xalqaro valyutani qo'llab-quvvatlash\n"
            "• O'zbek so'mi (UZS) kursi — CBU API orqali\n\n"
            "🌐 <b>Kurs manbalari:</b>\n"
            "• frankfurter.app\n"
            "• cbu.uz\n\n"
            "📬 <b>Murojaat uchun:</b> @sarvar_vx\n\n"
            "⚡️ <i>Powered by CLX Studio</i>"
        ),
        parse_mode="HTML",
    )