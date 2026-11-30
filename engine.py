"""Small, importable genetic-algorithm engine for closed drone routes."""
import math
import random
from typing import TypeAlias

Point: TypeAlias = tuple[int, int]
Route: TypeAlias = list[Point]


def calculate_distance(a: Point, b: Point) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def route_distance(route: Route) -> float:
    if not route:
        return 0.0
    return sum(calculate_distance(point, route[(index + 1) % len(route)]) for index, point in enumerate(route))


def route_fitness(route: Route) -> float:
    return 1 / (route_distance(route) + 1e-6)


def create_route(points: list[Point]) -> Route:
    return random.sample(points, len(points))


def create_initial_population(size: int, points: list[Point]) -> list[Route]:
    return [create_route(points) for _ in range(size)]


def tournament_selection(population: list[Route], tournament_size: int = 5) -> Route:
    contestants = random.sample(population, min(tournament_size, len(population)))
    return min(contestants, key=route_distance)


def crossover(parent_a: Route, parent_b: Route) -> Route:
    """Ordered crossover that preserves duplicate-coordinate occurrences safely."""
    if not parent_a:
        return []
    start, end = sorted((random.randrange(len(parent_a)), random.randrange(len(parent_a))))
    child: Route = [None] * len(parent_a)  # type: ignore[list-item]
    child[start : end + 1] = parent_a[start : end + 1]
    remaining = list(parent_b)
    for gene in child[start : end + 1]:
        remaining.remove(gene)
    empty = (index for index, gene in enumerate(child) if gene is None)
    for index, gene in zip(empty, remaining):
        child[index] = gene
    return child


def mutate(route: Route, mutation_rate: float = 0.05) -> Route:
    result = route.copy()
    if len(result) > 1 and random.random() < mutation_rate:
        a, b = random.sample(range(len(result)), 2)
        result[a], result[b] = result[b], result[a]
    return result


def next_generation(population: list[Route], mutation_rate: float = 0.05, elite_count: int = 1) -> list[Route]:
    elites = sorted(population, key=route_distance)[:max(0, elite_count)]
    next_population = [route.copy() for route in elites]
    while len(next_population) < len(population):
        parent_a = tournament_selection(population)
        parent_b = tournament_selection(population)
        next_population.append(mutate(crossover(parent_a, parent_b), mutation_rate))
    return next_population


def run(points: list[Point], generations: int = 100, population_size: int = 50) -> tuple[Route, float]:
    population = create_initial_population(population_size, points)
    best = min(population, key=route_distance)
    best_distance = route_distance(best)
    for _ in range(generations):
        population = next_generation(population)
        candidate = min(population, key=route_distance)
        if route_distance(candidate) < best_distance:
            best, best_distance = candidate.copy(), route_distance(candidate)
    return best, best_distance


if __name__ == "__main__":
    points = [(random.randint(0, 500), random.randint(0, 500)) for _ in range(10)]
    route, distance = run(points)
    print(f"Locations: {len(points)} | Best closed-route distance: {distance:.2f} simulated pixels")
    print(route)
