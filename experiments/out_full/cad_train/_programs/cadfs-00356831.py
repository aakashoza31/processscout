import sand3d as s3d

SIZE = 25
INNER_INSET = SIZE / 4
INNER_SIZE = SIZE - 2 * INNER_INSET
DEPTH = SIZE / 2

ring = s3d.extrude("Square ring", s3d.rect(SIZE, SIZE), DEPTH)
s3d.pocket(ring, s3d.rect(INNER_SIZE, INNER_SIZE), depth=DEPTH)
s3d.transform(ring, x=0, y=0, z=0)
