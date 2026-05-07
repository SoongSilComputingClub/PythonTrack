import random

# 사전 제공되는 코드

def generate_computer_numbers():
    """1~9 사이의 서로 다른 숫자 3개를 만든다."""
    return random.sample(range(1, 10), 3)




# 작성해야 할 부분

def is_valid_input(user_input):
    # TODO: user_input이 유효한지 검사하는 코드를 작성한다.
    # 유효한 입력은 다음과 같은 조건을 모두 만족해야 한다.
    # 1. 길이가 3이어야 한다.
    # 2. 모든 문자가 숫자여야 한다.
    # 3. 숫자 사이에 중복이 없어야 한다.
    # 4. 숫자 사이에 0이 없어야 한다.
    # 예시입력1: "123"
    # 예시출력1: True
    # 예시입력2: "112"
    # 예시출력2: False (중복된 숫자)
    # 예시입력3: "12"
    # 예시출력3: False (길이가 3이 아님)
    # 예시입력4: "12a"
    # 예시출력4: False (숫자가 아닌 문자 포함)
    ...

def parse_user_input(user_input):
    # TODO: 사용자 입력을 파싱하여 숫자 리스트로 변환하는 코드를 작성한다.
    # 예시 입력: "123"
    # 예시 출력: [1, 2, 3]
    ...

def judge(computer_numbers, user_numbers):
    # TODO: 컴퓨터 숫자와 사용자 숫자를 비교하여 스트라이크와 볼의 개수를 계산하는 코드를 작성한다.
    # 스트라이크: 숫자와 위치가 모두 일치하는 경우
    # 볼: 숫자는 일치하지만 위치가 다른 경우
    # 예시 입력1: computer_numbers = [1, 2, 3], user_numbers = [1, 3, 2]
    # 예시 출력1: 1, 2    <- (1 스트라이크, 2 볼)
    # 예시 입력2: computer_numbers = [1, 2, 3], user_numbers = [4, 5, 6]
    # 예시 출력2: 0, 0    <- (0 스트라이크, 0 볼)
    # 예시 입력3: computer_numbers = [1, 2, 3], user_numbers = [1, 2, 3]
    # 예시 출력3: 3, 0    <- (3 스트라이크, 0 볼)
    strikes, balls = 0, 0

    return strikes, balls








def play():
    baseball_numbers = generate_computer_numbers()
    print("컴퓨터가 숫자를 생성했습니다. 게임을 시작합니다!")

    while True:
        user_input = input("숫자를 입력하세요: ")
        if not is_valid_input(user_input):
            print("유효하지 않은 입력입니다. 다시 입력해주세요.")
            continue

        user_numbers = parse_user_input(user_input)
        strikes, balls = judge(baseball_numbers, user_numbers)

        if strikes == 3:
            print("축하합니다! 정답을 맞추셨습니다.")
            break
        else:
            print(f"{strikes} 스트라이크, {balls} 볼")

if __name__ == "__main__":
    play()