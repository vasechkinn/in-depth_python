import asyncio
import random

# Реализуйте корутину say_hello , которая с использованием await asyncio.sleep(1) делает
# паузу в одну секунду, а затем выводит сообщение Привет! .

async def say_hallo():
    await asyncio.sleep(1)
    print('hello!')

# if __name__ == '__main__':
#     asyncio.run(say_hallo())

# Напишите корутину delayed_print(text, delay) , которая ожидает заданное количество секунд и
# затем выводит переданный текст

async def delayed_print(text: str, delay: int):
    if not isinstance(delay, int):  raise TypeError('net')
    if delay < 0:  raise ValueError

    if not isinstance(text, str):  raise TypeError('net')

    await asyncio.sleep(delay)
    print(text)

async def main():
    t1 = asyncio.create_task(say_hallo())
    t2 = asyncio.create_task(delayed_print('qwertyuio', 5))

    await asyncio.gather(t1, t2)

# if __name__ == '__main__':
#     asyncio.run(main())

# Создайте список из трёх корутин, каждая из которых делает задержку от 1 до 3 секунд и
# выводит номер своей задачи.

async def corutina_1():
    print('corutina 1 satrt')
    await asyncio.sleep(1)
    print('corutina 1 end')

async def corutina_2():
    print('corutina 2 satrt')
    await asyncio.sleep(2)
    print('corutina 2 end')

async def corutina_3():
    print('corutina 3 satrt')
    await asyncio.sleep(3)
    print('corutina 3 end')

async def main():
    t1 = asyncio.create_task(corutina_1())
    t2 = asyncio.create_task(corutina_2())
    t3 = asyncio.create_task(corutina_3())

    await asyncio.gather(t1, t2, t3)

# if __name__ == '__main__':
#     asyncio.run(main())

# Реализуйте корутину countdown(n) , которая выводит числа от n до 1 с интервалом в одну
# секунду между выводами

def generator(n):
    while n >= 1:
        yield n
        n -= 1

async def countdown(n):
    for elem in generator(n):
        print(elem)
        await asyncio.sleep(1)

# if __name__ == '__main__':
#     asyncio.run(countdown(3))

# Напишите корутину fetch_data(index) , которая делает паузу на случайное количество секунд
# от 1 до 5 и возвращает строку "Данные {index} получены" 
async def fetch_data(index):
    rand = random.randint(1, 5)
    await asyncio.sleep(rand)

    print(f"Данные {index} получены за {rand} секунд(ы)")

if __name__ == '__main__':
    asyncio.run(fetch_data('451567kljfdzxcvbhnjm'))
