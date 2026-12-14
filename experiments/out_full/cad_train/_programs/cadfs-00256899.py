import sand3d as s3d

WIDTH = 450
HEIGHT = 250
THICKNESS = 4
SIDE_INSET = 4
SIDE_GAP = 40
SIDE_GAP_STARTS = [20, 100, 190]
TOP_INSET = 4
TOP_NOTCHES = [(-20, -65), (-125, -195), (-255, -325), (-385, -430)]

plate = s3d.extrude("ParametricPlate", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2 + 20),
    (WIDTH / 2 - SIDE_INSET, -HEIGHT / 2 + 20),
    (WIDTH / 2 - SIDE_INSET, -HEIGHT / 2 + 60),
    (WIDTH / 2, -HEIGHT / 2 + 60),
    (WIDTH / 2, -HEIGHT / 2 + 100),
    (WIDTH / 2 - SIDE_INSET, -HEIGHT / 2 + 100),
    (WIDTH / 2 - SIDE_INSET, -HEIGHT / 2 + 140),
    (WIDTH / 2, -HEIGHT / 2 + 140),
    (WIDTH / 2, -HEIGHT / 2 + 190),
    (WIDTH / 2 - SIDE_INSET, -HEIGHT / 2 + 190),
    (WIDTH / 2 - SIDE_INSET, -HEIGHT / 2 + 230),
    (WIDTH / 2, -HEIGHT / 2 + 230),
    (WIDTH / 2, HEIGHT / 2),
    (WIDTH / 2 - 20, HEIGHT / 2),
    (WIDTH / 2 - 20, HEIGHT / 2 - TOP_INSET),
    (WIDTH / 2 - 65, HEIGHT / 2 - TOP_INSET),
    (WIDTH / 2 - 65, HEIGHT / 2),
    (WIDTH / 2 - 125, HEIGHT / 2),
    (WIDTH / 2 - 125, HEIGHT / 2 - TOP_INSET),
    (WIDTH / 2 - 195, HEIGHT / 2 - TOP_INSET),
    (WIDTH / 2 - 195, HEIGHT / 2),
    (WIDTH / 2 - 255, HEIGHT / 2),
    (WIDTH / 2 - 255, HEIGHT / 2 - TOP_INSET),
    (WIDTH / 2 - 325, HEIGHT / 2 - TOP_INSET),
    (WIDTH / 2 - 325, HEIGHT / 2),
    (WIDTH / 2 - 385, HEIGHT / 2),
    (WIDTH / 2 - 385, HEIGHT / 2 - TOP_INSET),
    (WIDTH / 2 - 430, HEIGHT / 2 - TOP_INSET),
    (WIDTH / 2 - 430, HEIGHT / 2),
    (-WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2, -HEIGHT / 2 + 230),
    (-WIDTH / 2 + SIDE_INSET, -HEIGHT / 2 + 230),
    (-WIDTH / 2 + SIDE_INSET, -HEIGHT / 2 + 190),
    (-WIDTH / 2, -HEIGHT / 2 + 190),
    (-WIDTH / 2, -HEIGHT / 2 + 140),
    (-WIDTH / 2 + SIDE_INSET, -HEIGHT / 2 + 140),
    (-WIDTH / 2 + SIDE_INSET, -HEIGHT / 2 + 100),
    (-WIDTH / 2, -HEIGHT / 2 + 100),
    (-WIDTH / 2, -HEIGHT / 2 + 60),
    (-WIDTH / 2 + SIDE_INSET, -HEIGHT / 2 + 60),
    (-WIDTH / 2 + SIDE_INSET, -HEIGHT / 2 + 20),
    (-WIDTH / 2, -HEIGHT / 2 + 20),
]), THICKNESS)