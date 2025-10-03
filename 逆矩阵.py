import time
#输出矩阵
def matrixout(mx):
    # 获取矩阵的行数和列数
    rows1, cols1 = len(mx), len(mx[0])

    # 遍历矩阵的每一行
    for i in range(rows1):
        print("|",end=" ")
        # 遍历当前行的每一列元素并打印
        for j in range(cols1):
            print(mx[i][j],end=" ")
        print("|")

#获得转置矩阵
def transposematrix(mx):
    rows1, cols1 = len(mx), len(mx[0])
    # 创建新的矩阵来存放转置结果
    transposed = [[0 for _ in range(rows1)] for _ in range(cols1)]
    for i in range(rows1):
        for j in range(cols1):
            transposed[j][i] = mx[i][j]
    return transposed


#老师的代码计算矩阵的余子式，获取矩阵的子矩阵
def getMatrixMinor(m,i,j):
    return [row[:j] + row[j+1:] for row in (m[:i]+m[i+1:])]
#row[:j]：获取第j列之前的所有元素
#row[j+1:]：获取第j列之后的所有元素
#通过 + 将两部分合并，实现跳过第j列的效果

#行列式计算행렬식 계산递归재귀
def getMatrixDeteminant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    if len(matrix) == 2:
        return matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]
    determinant = 0 #初始化行列式值为0
    for c in range(len(matrix)):
        determinant += ((-1)**c)*matrix[0][c]*getMatrixDeteminant(getMatrixMinor(matrix,0,c))#使用了拉普拉斯展开定理
        '''遍历第一行的每个列索引
        ((-1) ** c)：计算符号因子，遵循 $(-1) ^ {i + j}$ 规则（这里i = 0，j = c）
        matrix[0][c]：取第一行第c列的元素
        getMatrixMinor(matrix, 0, c)：获取删除第0行第c列后的子矩阵
        getMatrixDeteminant(...)：递归计算子矩阵的行列式'''
    return determinant



#역행렬이 존재하는지 확인 逆矩阵是否存在
def has_inverse(matrix):
    #判断行列式的绝对值是否小于一个极小值（1e-6）来确定矩阵是否可逆.越接近0，则不可逆
    determinant = getMatrixDeteminant(matrix)
    if abs(determinant)<1e-6:
        return False
    return True

#逆矩阵计算
def getMatrixInverse(m):
    '''对于任意n阶可逆矩阵，逆矩阵的计算公式为：A⁻¹ = (1 / | A |) × adj(A)
    其中：| A | 是矩阵A的行列式
    adj(A)是矩阵A的伴随矩阵
    2.伴随矩阵的计算
        伴随矩阵是代数余子式矩阵的转置：
    计算代数余子式：
    对于矩阵中每个元素aᵢⱼ，计算其代数余子式：
    Aᵢⱼ = (-1)ⁱ⁺ʲ × Mᵢⱼ
    其中Mᵢⱼ是删除第i行第j列后的子矩阵的行列式
    构造伴随矩阵：将所有代数余子式组成矩阵，然后转置得到伴随矩阵'''
    determinant = getMatrixDeteminant(m)  # 先获得行列式
    if len(m) == 1:#矩阵阶数等于1，则逆矩阵就是矩阵的倒数#행렬의 차수가 1이면 역행렬은 행렬의 역수이다
        return [1.0 / m[0][0]]
    if len(m) == 2:#矩阵阶数等于2，则逆矩阵就是矩阵的直接逆矩阵，没有子矩阵
        # 행렬의 차수가 2이면 역행렬은 부분행렬이 없는 행렬의 직접 역행렬입니다.
        return [[m[1][1] / determinant, -1 * m[0][1] / determinant],
                [-1 * m[1][0] / determinant, m[0][0] / determinant]]
    cofactors = []#余子式存放的列表
    for r in range(len(m)):
        cofactorRow = []#子矩阵的余子式矩阵 부분 행렬의 여인자 행렬
        for c in range(len(m)):#遍历矩阵的第r行的每一个数
            minor = getMatrixMinor(m, r, c)#获得余子式나머지를 얻으세요
            cofactorRow.append(((-1)**(r+c)) * getMatrixDeteminant(minor))
            # 计算代数余子式加入cofactorRow。cofactorRow 列表存储矩阵一行中的所有代数余子式
            # 대수 여인자를 계산하여 cofactorRow에 추가합니다.
            # cofactorRow 리스트는 행렬의 행에 있는 모든 대수 여인자를 저장합니다.
        cofactors.append(cofactorRow)#将子r维矩阵的余子式矩阵加入cofactors
    adjugate = transposematrix(cofactors)
    # 伴随矩阵 = 代数余子式矩阵的转置，使用transposematrix函数将代数余子式矩阵转置
    # 보조 행렬 = 대수적 여인자 행렬의 전치행렬, transposematrix 함수를 사용하여 대수적 여인자 행렬을 전치합니다.
    for i in range(len(adjugate)):
        for j in range(len(adjugate)):
            adjugate[i][j] /= determinant
            #将伴随矩阵的每个元素除以行列式，计算逆矩阵역행렬을 계산하려면 보조행렬의 각 요소를 행렬식으로 나누세요.
    return adjugate


#Gauss-Jordan 法
def gauss_jordan_inverse(matrix):
    n = len(matrix)#矩阵的列数#행렬의 열 수
    # 构造增广矩阵 [A | I]
    aug = [row[:] + [0.0]*n for row in matrix]
    #aug，它的每一行都是原始矩阵 matrix 的一行，后面跟着 n 个 0。这相当于创建了 [A∣0]
    # aug, 각 행은 원래 행렬의 행 뒤에 n개의 0이 붙은 행입니다. 이는 [A|0]을 생성하는 것과 같습니다.
    for i in range(n):
        aug[i][n+i] = 1.0
        # aug[i][n+i] = 1.0: 이 루프는 오른쪽 절반의 대각선 요소를 1로 설정하여 0 행렬을 단위 행렬 I로 바꾸고 마지막으로 [A|I]를 얻는 역할을 합니다.
        #aug[i][n+i] = 1.0：这个循环负责将右半部分的对角线元素设为 1，从而把 0 矩阵变成了单位矩阵 I，最终得到 [A∣I]。
    # 进行行变换
    for i in range(n):
        # 1. 找主元# 1. 피벗을 찾으세요.
        pivot = aug[i][i]
        if abs(pivot) < 1e-10:#1e-10 这样的极小值来代替判断是否为严格的零1e-10은 엄밀히 0인지 아닌지의 판단을 대체하는 최소값으로 사용됩니다.
            # 如果主元（对角线元素）为0, 尝试换行寻找当前列第一个非零元素作为主元
            # 피벗(대각선 요소)이 0인 경우 현재 열에서 피벗으로 첫 번째 0이 아닌 요소를 래핑하여 찾습니다.
            for j in range(i+1, n):
                if abs(aug[j][i]) > 1e-10:
                    aug[i], aug[j] = aug[j], aug[i]
                    pivot = aug[i][i]
                    break
            else:#找不到非零元素，则抛出异常0이 아닌 요소가 발견되지 않으면 예외가 발생합니다.
                raise ValueError("역행렬이 존재하지 않습니다 (가우스-조던).")
        # 2. 主元行归一化2. 피벗 행 정규화
        for j in range(2*n):
            aug[i][j] /= pivot
            #就是对当前行 i 的每一个元素 j 都执行 除以 pivot 的操作使，主元变为 1

        # 3. 消去其他行的该列。用当前行 i 将同一列中所有其他行 k 的元素消成 0。
        # 3. 다른 행의 열을 제거합니다. 현재 행 i를 사용하여 같은 열에 있는 다른 모든 행 k의 요소를 0으로 제거합니다.
        for k in range(n):
            if k != i:#确保我们不消除自己（不让主元行自己减自己）
                factor = aug[k][i]#它获取目标行 k 在主元列 i 上的元素。即被消除元素
                                # 피벗 열 i의 대상 행 k의 요소를 가져옵니다. 즉, 제거된 요소입니다.
                for j in range(2*n):
                    aug[k][j] -= factor * aug[i][j]

    # 提取右半部分作为逆矩阵오른쪽 절반을 역행렬로 추출합니다.
    inverse = [row[n:] for row in aug]
    return inverse
# ========== 主程序执行部分 ==========
def main():
    try:
        # 정방행렬 차수 입력 (행과 열의 크기)
        # 输入方阵的阶数（行和列的大小）
        k = int(input("정방행렬의 차수를 입력하시오: "))
        if k <= 0:
            print("차수는 양의 정수여야 합니다.")  # 阶数必须是正整数
            return

        # 사용자에게 행렬 A 입력 안내
        # 提示用户输入矩阵 A
        print(f"{k}x{k} 정방행렬 A를 입력하세요 (각 행을 공백으로 구분하여 한 줄씩 입력):")
        matrix_a = []  # 빈 행렬 초기화 / 初始化空矩阵

        # 행렬의 각 행 입력 받기
        # 输入矩阵的每一行
        for i in range(k):
            while True:
                try:
                    # i번째 행 입력 / 输入第 i 行
                    row_input = input(f"{i+1}행: ").strip()

                    # 공백으로 구분된 입력값을 float형 리스트로 변환
                    # 将以空格分隔的输入值转换为浮点型列表
                    row_values = [float(x) for x in row_input.split()]

                    # 입력된 값의 개수가 k와 일치하지 않으면 오류
                    # 如果输入的值数量与 k 不符则报错
                    if len(row_values) != k:
                        print(f"입력 오류: 정확히 {k}개의 값을 입력해야 합니다.")  # 输入错误：必须准确输入 k 个值
                        continue

                    # 유효한 행은 행렬에 추가 / 将有效的行加入矩阵
                    matrix_a.append(row_values)
                    break
                except ValueError:
                    # 숫자가 아닌 값이 입력된 경우 예외 처리
                    # 处理非数字输入的异常
                    print("입력 오류: 숫자만 입력해주세요.")  # 输入错误：只能输入数字

        # 역행렬 존재 여부 확인 / 检查是否存在逆矩阵
        if has_inverse(matrix_a) == True:
            print("\n해당 행렬의 역행렬은 다음과 같습니다:")  # 该矩阵的逆矩阵如下：
            # 역행렬 계산 / 计算逆矩阵
            inverse_det = getMatrixInverse(matrix_a)
            # 역행렬 출력 / 输出逆矩阵
            matrixout(inverse_det)


            print("\n[가우스-조던 방법]으로 구한 역행렬:")
            inverse_gj = gauss_jordan_inverse(matrix_a)
            matrixout(inverse_gj)

            #判断矩阵是否相同
            same = True
            for i in range(k):
                for j in range(k):
                    if abs(inverse_det[i][j] - inverse_gj[i][j]) > 1e-6:
                        same = False
                        break
            if same:
                print("\n두 방법의 결과가 동일합니다.")
            else:
                print("\n두 방법의 결과가 다릅니다.")

        else:
            print("\n역행렬이 존재하지 않습니다.")

    except ValueError:
        # 차수 입력 시 정수가 아닌 경우 처리
        # 输入阶数时不是整数的情况处理
        print("입력 오류: 정수를 입력해주세요.")  # 输入错误：请输入整数
    except Exception as e:
        # 예기치 못한 오류 처리 / 处理意外错误
        print(f"예상치 못한 오류가 발생했습니다: {e}")  # 发生了意料之外的错误
    print()

# 프로그램 시작점 / 程序入口
if __name__ == "__main__":
    main()






