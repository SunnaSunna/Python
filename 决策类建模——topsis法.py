import numpy as np

#一、从用户输入中接收参评数目和指标数目，并将输入的字符串转换为
# 数值
print('请输入参评的数目')
people=int(input())  #将进行参评的人数类型转换为数值类型
print('请输入参评的指标数目')
###在matlab里面字符串使用单引号，但是在python里面单双三都可 
index=int(input())
###在python里面input返回的都是字符类型

#二、接受用户输入的指标类型矩阵，用于指示后续是否需要进行正向化
print('请输入类型矩阵：1.极大型 2.极小型 3.中间型 4.区间型')
kind=input().split(" ")  #将输入的字符串按空格分割，形成列表
#这里的split是字符串str的相关用法
###split是将字符串按照指定的字符进行分隔，返回的是包含分割
# 以后的小字符串的列表
#在python中小括号代表的是元组，中括号代表的是列表


#接受用户输入的矩阵并转换成numpy数组
print('请输入矩阵：')
A=np.zeros(shape=(people,index))  #将评选的人数和指标作为矩
#阵的行和列进行构造一个全零矩阵
###zeros是numpy里面的一个函数，用来创建全为0的矩阵，而矩
# 阵的大小是用后面的shape来规定的
###numpy.zeros(shape,dtype=float,order='C)
###shape:数组的形状，可以是一个整数，shape=(3)表示是一个一维
# 数组，shape=(2,3)表示是一个二维数组，必须指定
###dtype:数组的数据类型，可选参数，一般默认为float,也可以是
# 其他的类型int complex
###order:数组在内存中的存储顺序，可取参数，C是行存储，F是
# 列存储，默认是行存储


#三、进行初始数据的输入，并进行数据的类型转换
###range函数用于生成一个包含指定范围内的不可变序列
###range(start,end,step)
for i in range(people):  #这里的i是从0开始的，当people=3时，
    #相当于左闭右开区间
    A[i]=input().split(" ")  #接收每行的数据
    ###split拆开之后任然是字符串
    A[i]=list(map(float,A[i]))  #将接收到的字符串列表转换为
    #浮点数列表
   ###map其实就相当于将每一个A列表里面的字符都进行数据类型转换
   # 成浮点数，然后再将这一个个的数字
   ###连接成列表
    #这里的list()是一个函数，将可迭代对象转换成一个列表，类似于
    # 类型转换
print(f"输入的矩阵为：{A}\n") #打印输入的矩阵
#print的格式化输出

#四、定义极小型到极大型指标转化函数(四、五、六中的参数x都指的是某一个类型所有指标)
def minToMax(maxx,x):
    x=list(x)   #将输入的指标数据进行类型转换便成为列表
    ans=[[(maxx-e)] for e in x] #计算最大值与每个值的差，并
    #将其放在新列表中
    #ans是一个列表，这个列表里面的元素一个个列表，而这一个个列
    # 表的元素是最大值与e的差值
    return np.array(ans) #将列表转换为numpy数组并返回

#五、定义中间型到极大型指标转化函数
def midToMax(bestx,x):
    x=list(x)   #将输入的数据转化为列表
    m=[abs(e-bestx) for e in x]  #计算每个指标值与最优值
    #的绝对值，并且将这个结果存储在一个列表中
    M=max(m)
    if M==0:
        M=1  #防止最大值为0的情况
    ans=[[1-(e/M)] for e in m]  #计算每个差值占最大差值的比值，然后从1中减去，得到新的指标值
    return np.array(ans)

#六、区间型指标转换为最大行指标的函数
def regToMax(lowx,highx,x): 
    x=list(x)  #将输入的指标数据转换成列表
    M=max(lowx-min(x),max(x)-highx)  #计算指标值超出区间的最大距离
    if M==0 :
        M=1#防止出现最大距离为0的情况
    ans=[]#创建一个新的列表
    for i in range(len(x)):  #对列表进行len求长，i的取值范围是0.1.2（当x中有三个元素的时候）
        if x[i]<lowx:
            ans.append([1-(lowx-x[i]/M)])
            #append()是函数的用法，在ans这个列表的后面添加了一个元素为列表的元素
        elif x[i]>highx:
            ans.append([1-(x[i]-highx)/M])
        else:
            ans.append([1])#如果这个值正好在区间内的话就直接赋值为1，但是这个元素1放到ans列表中的时候要以列表的数据类型放入
    return np.array(ans)

#七、统一指标类型，将所有的指标都转化成极大型指标
X=np.zeros(shape=(people,1))  #构造一个单位列向量，用于后续对每一个指标进行矩阵正向化
for i in range(index):  #这里是指标的数量
    if kind[i]=='1':#本身就是极大型指标
        v=np.array(A[:,i])   #numpy.array表示的就是取出一个数组，而括号里面的东西对这个数组里面的元素又进行了规定
        #这里进行取矩阵中的元素，:表示从哪到哪  ,表示行号和列号进行分开  i在这里的选择语句中是1就决定了只能是第一列的元素
    elif kind[i]=='2':  #本身是极小型指标，就要先找到这一列指标中最大一个数值
        maxx=max(A[:,i]) #直接运用max函数和矩阵元素的直接取法找到这一个指标下最大的元素
        v=minToMax(maxx,A[:,i]) #传入转化函数，参数为这一个指标中最大的元素以及这一列的指标
        #在这里蜀黍觉得直接通过[]用法取出那一列的指标真的非常方便
    elif kind[i]=='3':  #中间型指标转换成最大型指标
        print("请输入最优值：")
        bestx=eval(input())
        v=midToMax(bestx,A[:,i])  #参数是最优值，以及这一行的指标
    elif kind[i]=='4':
        print("请输入最大值：")
        highx=eval(input())
        print("请输入最小值：")
        lowx=eval(input())
        v=regToMax(lowx,highx,A[:,i])
        #v是接收了指标类型转换后的矩阵
    if i==0:
        X=v.reshape(-1,1)  #如果是第一个指标，直接替换X数组
        ###reshape函数是用于改变数组形状的函数，它允许你将数组
        # 组织成不同的形状，而不改变数组中的数据
        ### reshape(,)的第一个参数表示改变后的数组的行数，第二个参数表示改变后的数组的列数
        ###当某一个参数为-1的时候表示行数或列数的某一个值是任意的，而另外一个才是不可变的数组大小
    else:
        X=np.hstack([X,v.reshape(-1,1)])  #如果不是第一个
        #指标，则将新指标列拼接到X矩阵中
        ###hstack是将列向量进行水平方向上的堆叠，两个参数表示
        # 把第一个数组和第二个数组进行水平方向后的数组
print(f"统一指标后的矩阵{X}")


#八、对统一指标后的矩阵进行标准化处理
X=X.astype('float')  #确保X矩阵的数据类型为浮点型
for j in range(index):  #对指标进行遍历
    X[:,j]=X[:,j]/np.sqrt(sum(X[:,j]**2))  #归一化后的元素
    #等于与原来的元素除以每一个元素的平方和再开跟
print(f"标准化处理后的矩阵为{X}")

#九、最大最小值距离的计算
#axis为0表示对列进行操作，为1表示对行进行操作
x_max=np.max(X,axis=0)  #计算标准化矩阵每一列的最大值
x_min=np.min(X,asis=0)  #计算标准化矩阵每一列的最小值
#x_min和x_max最后得到的都是两个数组，最优结果和最差结果
d_z=np.sqrt(np.sum(np.square((X-np.tile(x_max,(index,1)))),axis=1))  #计算每个人与最优情况的距离d+
d_f=np.sqrt(np.sum(np.square((X-np.tile(x_min,(index,1)))),axis=1))  #计算每个人与最差情况的距离d-
print(f"每个指标的最大值：{x_max}")
print(f"每个指标的最小值：{x_min}")
print(f"d+向量：{d_z}")
print(f"d_f向量{d_f}")

#十、计算每个参评对象的得分
s=d_f/(d_z+d_f)
Score=(s/sum(s))*100
for i in range(len(Score)):
    print(f"第{i+1}个标准化后百分制得分为：{Score[i]}")  #打印每个参评对象的得分

        



        
        




