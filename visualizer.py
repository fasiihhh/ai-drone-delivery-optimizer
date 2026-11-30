"""Pygame view of the same elitist genetic algorithm used by engine.py."""
import random
import sys

import pygame

from engine import create_initial_population, next_generation, route_distance


WIDTH, HEIGHT = 800, 600
KM_PER_PIXEL = 0.1


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Smart Drone Route - Genetic Algorithm")
    clock = pygame.time.Clock()
    points = [(random.randint(50, WIDTH - 50), random.randint(80, HEIGHT - 50)) for _ in range(25)]
    population = create_initial_population(100, points)
    best_route = min(population, key=route_distance)
    best_distance = route_distance(best_route)
    generation = 0
    font = pygame.font.SysFont("Arial", 24, bold=True)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        population = next_generation(population, mutation_rate=0.1, elite_count=1)
        candidate = min(population, key=route_distance)
        if route_distance(candidate) < best_distance:
            best_route, best_distance = candidate.copy(), route_distance(candidate)
        generation += 1
        screen.fill((30, 30, 30))
        for index, point in enumerate(best_route):
            pygame.draw.line(screen, (80, 255, 80), point, best_route[(index + 1) % len(best_route)], 2)
        for point in points:
            pygame.draw.circle(screen, (255, 80, 80), point, 6)
        screen.blit(font.render(f"Generation: {generation}", True, "white"), (20, 20))
        screen.blit(font.render(f"Best simulated distance: {best_distance * KM_PER_PIXEL:.2f} km", True, "white"), (20, 50))
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
