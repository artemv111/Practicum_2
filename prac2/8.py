druz,conf=map(int,input().split())
druz+=1
if conf>=druz:
    print(conf//druz)
elif conf<druz:
    print('Кол-во конфет меньше кол-ва друзей, следовательно разделить поровну нельзя')