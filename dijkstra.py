import heapq

# 데이터 설정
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


def dijkstra(start_index, vertex, weight):
    n = len(vertex)
    # 시작점으로부터 각 정점까지의 최단 거리를 무한대로 초기화
    distances = [INF] * n
    distances[start_index] = 0

    # (누적 가중치, 현재 정점)
    min_heap = [(0, start_index)]

    while min_heap:
        # 가장 누적 거리가 짧은 노드 선택
        current_dist, u = heapq.heappop(min_heap)

        # 힙에서 꺼낸 거리가 이미 기록된 거리보다 크다면 무시 (이미 방문 처리된 효과)
        if current_dist > distances[u]:
            continue

        # 인접 노드 확인
        for v in range(n):
            w = weight[u][v]
            # 연결되어 있고(INF가 아님), 거쳐가는 것이 더 빠를 경우
            if w != INF and w != 0:
                new_dist = current_dist + w
                if new_dist < distances[v]:
                    distances[v] = new_dist
                    heapq.heappush(min_heap, (new_dist, v))
                    print(f"거리 갱신: {vertex[u]} -> {vertex[v]}, 새로운 최단 거리: {new_dist}")

    return distances


# 실행: A 정점(인덱스 0)부터 시작
start_node = 0
result_distances = dijkstra(start_node, vertex, weight)

for i in range(len(vertex)):
    print(f"{vertex[start_node]} -> {vertex[i]}: {result_distances[i]}")