#灰色关联算法分为灰色关联分析和灰色关联评价
import numpy as np
#请输入矩阵[[55,24,10],[65,38,22],[75,40,18],[100,50,20]]
A=np.array(eval(input("请输入初始矩阵：")))
#eval会把字符串当成是python的列表，然后np.array又把列表
#看成是数组

#求出每一列的均值以供后续的数据预处理
Mean=np.mean(A,axis=0)
#numpy中的mean函数可以直接求行或者列的平均值

A_norm=A/Mean
#进行计算的时候Mean是（1，n)，然后进行复制，使其行数和A的
#行数相等，最后进行逐个元素的相除运算
#对矩阵进行预处理
#对矩阵的运算操作中，直接写上运算符表示对矩阵的元素进行运算
#而在运算符的后面加上一个.表示的是矩阵的运算
print("进行预处理之后的矩阵为：")
print(A_norm)

#母序列
Y=A_norm[:,0]  #这里的0是存储单元里面的第一列
#注意！！！虽然是第一列的元素，但是存储的时候还是按行存储的
#           所以后面要进行转化成列存储，再进行复制
#子序列
X=A_norm[:,1:]

#计算[X0-Xi]矩阵（在这里我们把X0定义为Y)
absX0_Xi=np.abs(X-np.tile(Y.reshape(-1,1),reps=(1,X.shape[1])))
#shape是一个元组的数据结构，shape[0]=行数 shape[1]=列数
#np.tile函数用于重复数组以构建更大的数组
#reps=(沿行方向复制，沿着列方向复制)
#计算两级最小差a
a=np.min(absX0_Xi)
#计算两级最大差b
b=np.max(absX0_Xi)

#分辨系数取0.5
rho=0.5

#计算子序列中每个指标与母序列的关联系数
gamma=(a+rho*b)/(absX0_Xi+rho*b)

print("子序列中各个指标的灰色关联度分别为")
print(np.mean(gamma,axis=0))

print(" ")
print(" ")
print(" ")


# #灰色关联算法的灰色关联评价
# #从用户输入中接收参评数目和指标数目，并将输入的字符串
# #转换成数值
# print("请输入参评数目")
# n=eval(input()) #接收参评数目，这里的eval是将输入的数目
# #转化成元组
# print("请输入指标数目")
# m=eval(input())#接收指标数目，并将输入转化成元组

# #接收用户输入的类型矩阵，指示指标的类型
# print("请输入类型矩阵：1.极大型 2.极小型 3.中间型 4.区间型")
# kind=input().split(" ") #将输入的字符串按空格分割，形成列表

# #接受用户输入的矩阵并形成numpy数组
# print("请输入矩阵")
# A=np.zeros(shape=(n,m))#初始化一个n行m列的全0矩阵
# for i in range(n):
#     A[i]=input().split(" ")#将输入的字符串划分成列表
#     A[i]=list(map(float,A[i]))
#     #这里可能不是很准确，要将每个数字形成的列表拼接起来，
#     #就像一张地图一样，形成一行的元素，这个元素是一个列表，
#     #然后这样的一个列表元素又作为数组的第i个元素
# print(f"输入的矩阵是{A}")

# #极小型指标转化为极大型指标
# def minTomax(maxx,x):
#     x=list(x)#将输入的指标列进行类型转化成列表
#     ans=[(maxx-e) for e in x]#计算最大值与每个指标的差，
#     #并将其放入新的列表中
#     return np.array(ans)

# #中间型指标转换成极大型指标
# def midTomax(bestx,x):
#     x=list(x)#将这一个指标转化成列表
#     h=[abs(e-bestx) for i in x]#计算每个值与优质的差
#     M=max(h)#找到最大的差
#     if M==0:
#         M=1
#     ans=[(1-e/M) for i in h]#每个差值占最大差值的比例
#     return np.array(ans)

# #区域型指标转化成极大型指标
# def regTomax(lowx,highx,x):
#     x=list(x)
#     M=max(lowx-min(x),max(x)-highx)
