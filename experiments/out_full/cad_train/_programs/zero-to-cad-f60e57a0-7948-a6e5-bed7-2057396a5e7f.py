import sand3d as s3d

OUTER_D = 42.5
INNER_D = 29.5
HEIGHT = 10

ring = s3d.revolve("rounded annular ring", [(INNER_D / 2, 0), (OUTER_D / 2 - 2, 0), (OUTER_D / 2 - 1.75, 0.35), (OUTER_D / 2 - 1.25, 1.1), (OUTER_D / 2 - 0.65, 2.1), (OUTER_D / 2 - 0.2, 3.3), (OUTER_D / 2, 5), (OUTER_D / 2 - 0.2, 6.7), (OUTER_D / 2 - 0.65, 7.9), (OUTER_D / 2 - 1.25, 8.9), (OUTER_D / 2 - 1.75, 9.65), (OUTER_D / 2 - 2, HEIGHT), (INNER_D / 2 + 1, HEIGHT), (INNER_D / 2, HEIGHT - 0.8)])