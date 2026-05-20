import sympy
List = []
listh = 1
from sympy import symbols, factor_terms

#정수 판별 함수
def Jung(Question, max_=10000) :
    while True:
        Answer = input(Question)
        try:
                
            if Answer > max_:
                print("입력값이 너무 큽니다. {max_} 이하로 입력해주세요")
                continue
            if Answer < min_:
                print("입력값이 너무 작습니다. {min_} 이상으로 입력해주세요")
                continue
            return int(Answer) 
        except ValueError:
            print("정수만 입력 가능합니다. 다시 입력해주세요.")
            
# 다항식 만들기

Maxh = Jung("최고차항의 차수는?", max_= 3, min_ = 2)

sangh = Jung("상수항은?")
List.append(sangh)
    

while listh <= Maxh:
    num = int(Jung(f"{listh} 차항 계수는?"))
    List.append(num)
    listh += 1
print(List) #임시

x = symbols('x')
k=0
kh=0

while kh  <=int(Maxh):
    k += List[int(Maxh)-int(kh)]*x**(int(Maxh)-int(kh))
    kh +=1

print(k)#임시

#공통인수로 묶기
k1 = 0
k1 += factor_terms(k)
print(k1)

