INF = 999
vertex = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
weight = [
    [0, 7, INF, INF, 3, 10, INF],
    [7, 0, 4, 10, 2, 6, INF],
    [INF, 4, 0, 2, INF, INF, INF],
    [INF, 10, 2, 0, 11, 9, 4],
    [3, 2, INF, 11, 0, 13, 5],
    [10, 6, INF, 9, 13, 0, INF],
    [INF, INF, INF, 4, 5, INF, 0]
]


def print_matrix(matrix, labels, current_k):
    print(f"\n[현재 {current_k}를 거쳐가는 경로 계산 완료 후 행렬]")

    # 헤더 출력
    header = "    " + " ".join(f"{v:>4}" for v in labels)
    print(header)
    # 수정된 부분: 1.5를 제거하고 정수만큼만 반복 출력합니다.
    print("-" * (len(header) + 2))

    # 행 내용 출력
    for i, row in enumerate(matrix):
        row_str = f"{labels[i]} | "
        for val in row:
            display_val = "INF" if val >= INF else str(val)
            row_str += f"{display_val:>4} "
        print(row_str)
    print("\n")


def floyd_warshall_sim(vertex, weight):
    n = len(vertex)
    d = [list(row) for row in weight]

    # 초기 상태 출력
    print_matrix(d, vertex, "초기 상태")

    for m in range(n):
        print(f">>> {vertex[m]} 노드를 거쳐가는 최단 경로 확인 중...")
        for i in range(n):
            for j in range(n):
                if d[i][j] > d[i][m] + d[m][j]:
                    d[i][j] = d[i][m] + d[m][j]

        # 각 m 단계가 끝날 때마다 표 출력
        print_matrix(d, vertex, vertex[m])

    return d


result = floyd_warshall_sim(vertex, weight)