from aiogram.fsm.state import State, StatesGroup


class Form(StatesGroup):
    waiting_first_currency = State()
    waiting_second_currency = State()
    waiting_current_amount = State()