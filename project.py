import sympy
List = []
listh = 1
from sympy import symbols, factor_terms, sympify, solve, Poly, factor

#정수 판별 함수
def Jung(Question, max_=10000, min_ = 0) :
    while True:
        try:
            Answer = int(input(Question))
            if Answer > max_:
                print(f"입력값이 너무 큽니다. {max_} 이하로 입력해주세요")
                continue
            if Answer < min_:
                print(f"입력값이 너무 작습니다. {min_} 이상으로 입력해주세요")
                continue
            return int(Answer) 
        except ValueError:
            print("정수만 입력 가능합니다. 다시 입력해주세요.")
            
# 다항식 만들기

Maxh = Jung("최고차항의 차수는?", max_=3, min_=2)

sangh = Jung("상수항은?")
List.append(sangh)
    

while listh <= Maxh:
    num = int(Jung(f"{listh} 차항 계수는?"))
    List.append(num)
    listh += 1

x = symbols('x')
k=0
kh=0

while kh  <=int(Maxh):
    k += List[int(Maxh)-int(kh)]*x**(int(Maxh)-int(kh))
    kh +=1

print(f"주어진 다항식은 + {k}")#임시

#공통인수로 묶기
k1 = 0
k1 += factor_terms(k)
print("ㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡ")
print("1.공통인수로 묶기")
print(k1)

roots = solve(k1, x)

if not roots:
    print("유리수 범위 내에서 인수정리가 가능한 근이 없습니다.")
else:
    first_root = roots[0]
    Insu = x - first_root
    
    quotient, remainder = Poly(k1, x).div(Poly(Insu, x))
    final_factored = factor(k1)
    print("ㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡ")
    print("2.인수정리")
    print(final_factored)