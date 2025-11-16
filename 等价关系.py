#  关系矩阵输入（5×5）
#  관계 행렬 입력 (5×5)
def input_relation_matrix():
    #请输入 5×5 的关系矩阵
    print("5×5의 관계 행렬을 입력하세요：")
    matrix = []
    for i in range(5):
        row = list(map(int, input(f"第 {i+1} 行：").split()))
        #输入错误，请重新输入只包含0和1的5个数字
        while len(row) != 5 or any(x not in (0, 1) for x in row):
            print("수입 자못 ，0과 1만 포함된 숫자 5개를 다시 입력하세요.：")
            row = list(map(int, input(f"第 {i+1} 行：").split()))
        matrix.append(row)
    return matrix

#  自反性
#  반사성
def is_reflexive(matrix):
    # 判断给定的关系矩阵是否表示一个自反关系
    # 自反关系的定义：对于集合中的每个元素a，都有(a,a)属于该关系
    # 在关系矩阵中表现为所有对角线元素都为1
    for i in range(len(matrix)):
        # 检查主对角线上的每个元素是否为1
        if matrix[i][i] != 1:
            return False  # 如果发现任何一个对角线元素不为1，则不是自反关系
    return True  # 所有对角线元素都为1，是自反关系

#  对称性
#  대칭성
def is_symmetric(matrix):
    # 检查关系矩阵是否具有对称性
    # 对称性的定义：如果对于所有的i,j，当matrix[i][j]=1时，必有matrix[j][i]=1，则称关系是对称的
    # 관계 행렬이 대칭성을 갖는지 검사
    # 대칭성의 정의: 모든 i,j에 대해 matrix[i][j]=1이면 반드시 matrix[j][i]=1이어야 하며, 이러한 관계를 대칭적이라 함
    for i in range(5):
        for j in range(5):
            # 如果matrix[i][j]与matrix[j][i]不相等，说明不满足对称性
            # matrix[i][j]와 matrix[j][i]가 서로 다르면 대칭성을 만족하지 않음
            if matrix[i][j] != matrix[j][i]:
                return False
    # 所有元素都满足对称性条件
    # 모든 원소가 대칭성 조건을 만족함
    return True

#  布尔矩阵乘法（用于传递）
#  불리언 행렬 곱셈 (전이성 확인에 사용)
def boolean_mult(A, B):
    size = 5
    result = [[0] * size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            for k in range(size):
                if A[i][k] and B[k][j]:
                    result[i][j] = 1
                    break
    return result

#  传递性
#  전이성
def is_transitive(matrix):
    # 传递性的定义：对于任意的i,j,k，如果(i,j)∈R且(j,k)∈R，则必须有(i,k)∈R
    # 전이성의 정의: 임의의 i,j,k에 대해 (i,j)∈R이고 (j,k)∈R이면 반드시 (i,k)∈R이어야 함
    size = 5
    # 初始化power为原矩阵，用于计算矩阵的幂次。power를 원래 행렬로 초기화하여 행렬의 거듭제곱 계산에 사용
    power = [row[:] for row in matrix]
    # 初始化closure为原矩阵，用于计算传递闭包。closure를 원래 행렬로 초기화하여 전이 폐쇄 계산에 사용
    closure = [row[:] for row in matrix]
    # 计算M^2, M^3, ..., M^n并累加到传递闭包中。M^2, M^3, ..., M^n을 계산하여 전이 폐쇄에 누적
    for _ in range(1, size):
        # 计算下一次幂次：power = power * matrix다음 거듭제곱 계산: power = power * matrix
        power = boolean_mult(power, matrix)  # M², M³...
        # 将当前幂次的结果加入到传递闭包中（布尔或运算）
        # 현재 거듭제곱 결과를 전이 폐쇄에 추가 (불리언 OR 연산)
        for i in range(size):
            for j in range(size):
                closure[i][j] |= power[i][j]
    # 如果传递闭包等于原矩阵，则说明原关系已具备传递性
    # 전이 폐쇄가 원래 행렬과 같으면 원래 관계가 전이성을 갖는 것임
    return closure == matrix

#  自反闭包
#  반사적 폐쇄
def reflexive_closure(matrix):
    # 自反闭包定义：在原有关系的基础上，添加最少的有序对使其满足自反性
    # 반사적 폐쇄 정의: 기존 관계에 최소한의 순서쌍을 추가하여 반사성을 만족하도록 함
    # 즉, 모든 (a,a) 쌍이 포함되도록 확장하는 가장 작은 관계据
    # 원래 행렬의 복사본을 생성하여
    new = [row[:] for row in matrix]
    # 对于每个元素，确保对角线上的值为1
    # 각 원소에 대해 대각선 값이 1인지 확인
    for i in range(5):
        # 设置对角线元素为1，保证自反性
        # 대각선 원소를 1로 설정하여 반사성 보장
        new[i][i] = 1
    return new
#  对称闭包
#  대칭적 폐쇄
def symmetric_closure(matrix):
    #如果(a,b)属于关系R，则(b,a)也必须属于对称闭包
    #(a,b)가 관계R에 속하면 (b,a)도 대칭적 폐쇄에 반드시 속해야 함
    new = [row[:] for row in matrix]
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == 1:
                # 添加对称的有序对，确保对称性대칭적인 순서쌍을 추가하여
                new[j][i] = 1

    return new

#  传递闭包（Warshall）
#  전이적 폐쇄 (Warshall 알고리즘)
def transitive_closure(matrix):
    # 传递闭包定义：在原有关系的基础上，添加最少的有序对使其满足传递性
    # 如果(a,b)和(b,c)属于关系R，则(a,c)也必须属于传递闭包
    # 즉, (a,b)와 (b,c)가 관계R에 속하면 (a,c)도 전이적 폐쇄에 반드시 속해야 함
    new = [row[:] for row in matrix]
    # Warshall算法的核心三重循环
    # Warshall 알고리즘의 핵심 삼중 루프
    # k作为中间节点
    # k를 중간 노드로 사용
    for k in range(5):
        # i作为起始节点
        # i를 시작 노드로 사용
        for i in range(5):
            # j作为终止节点
            # j를 종료 노드로 사용
            for j in range(5):
                # 如果存在路径 i->k 和 k->j，则添加路径 i->j경로 i->k와 k->j가 존재하면 경로 i->j를 추가
                # 布尔或运算更新传递关系불리언 OR 연산으로 전이 관계 갱신
                new[i][j] |= (new[i][k] and new[k][j])
    return new

#  等价类计算
#  동치류 계산
def equivalence_classes(matrix, A):
    # 等价类定义：对于集合A中的每个元素，找出与其相关的所有元素组成的集合
    # 동치류 정의: 집합 A의 각 원소에 대해 그것과 관련된 모든 원소들로 구성된 집합을 찾음
    classes = []#等价类列表
    # 遍历每个元素，计算其等价类。각 원소를 순회하며 그 동치류를 계산
    for i in range(5):
        # 构造第i个元素的等价类：所有与A[i]相关的元素构成的集合
        # i번째 원소의 동치류 생성: A[i]와 관련된 모든 원소들로 구성된 집합
        cls = {A[j] for j in range(5) if matrix[i][j] == 1}
        # 将构造好的等价类添加到结果列表中
        # 생성된 동치류를 결과 리스트에 추가
        classes.append(cls)
    return classes

#  打印矩阵
#  행렬 출력
def print_matrix(mat):
    for row in mat:
        print(" ".join(map(str, row)))
    print()

#  主流程
#  메인 프로세스
def main():
    A = [1, 2, 3, 4, 5]
    print("관계 행렬 입력")
    M = input_relation_matrix()
    print("입력된 관계 행렬")
    print_matrix(M)

    # 判断性质
    # 성질 판단
    r = is_reflexive(M)
    s = is_symmetric(M)
    t = is_transitive(M)
    print("반사성：", " 만족" if r else "불만족")
    print("대칭성：", "만족" if s else "불만족")
    print("전이성：", "만족" if t else "불만족")
    if r and s and t:
        print("이 관계는 동치관계입니다")
        #该关系是等价关系
        classes = equivalence_classes(M, A)
        for i in range(5):
            print(f"원소 {A[i]}의 동치류: ", classes[i])
            #元素 {A[i]} 的等价类：classes[i]
        return
    else:
        print("이 관계는 동치관계가 아니므로 폐쇄 처리를 진행합니다")
        #该关系不是等价关系，将进行闭包处理

    print("반사적 폐쇄")
    print("변환전 ：")
    print_matrix(M)
    R1 = reflexive_closure(M)
    print("변환후：")
    print_matrix(R1)

    # 对称閉包대칭적 폐쇄
    print("대칭적 폐쇄")
    print("변환전：")
    print_matrix(M)
    R2 = symmetric_closure(M)
    print("변환후：")
    print_matrix(R2)

    #传递閉包전이적 폐쇄
    print("전이적 폐쇄")
    print("변환전：")
    print_matrix(M)
    R3 = transitive_closure(M)
    print("변환후：")
    print_matrix(R3)

    #闭包后的最终等价관계判定 폐쇄 후 최종 동치관계 판정
    Final = transitive_closure(symmetric_closure(reflexive_closure(M)))
    print("세 가지 폐쇄를 거친 최종 관계")
    print_matrix(Final)

    if is_reflexive(Final) and is_symmetric(Final) and is_transitive(Final):
        print("최종적으로 동치관계가 됩니다")
        classes = equivalence_classes(Final, A)
        for i in range(5):
            print(f"원소 {A[i]}의 동치류: ", classes[i])


if __name__ == "__main__":
    main()
