import random

def guess_number():
    answer = random.randint(1, 100)
    print("【AI 領航員小遊戲】猜猜 1 到 100 之間的數字！")
    
    while True:
        guess = int(input("請輸入你猜的數字："))
        if guess < answer:
            print("太小了！再試一次。")
        elif guess > answer:
            print("太大了！再試一次。")
        else:
            print(f"恭喜你猜中了！答案就是 {answer}")
            break

if __name__ == "__main__":
    guess_number()