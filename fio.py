from typing import List

def fio(initials: List[str]) -> str:
    """Возвращает первые буквы переданного списка (Фамилия, Имя, Отчество)"""
    if len(initials) != 3:
        raise IndexError("Должно быть 3 элемента")

    result = []
    for name in initials:
        if not name:
            raise IndexError("Пустая строка в инициалах")
        result.append(name[0])

    return ''.join(result)