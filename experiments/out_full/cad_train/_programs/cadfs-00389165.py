import sand3d as s3d

WIDTH = 149.22
HEIGHT = 150.69
DEPTH = 80
ADDITION_DEPTH = 5

base = s3d.box("Base", WIDTH, HEIGHT, DEPTH)

# Circle centre coordinates and diameters from the sketch, rounded to 0.01 mm.
PAD_CIRCLES = [
    (-41.82, 33.71, 64.05),
    (37.20, 34.00, 60.76),
    (-47.88, -46.47, 4.08),
    (-41.03, -35.36, 66.53),
    (40.34, -37.07, 67.86),
]

def pad(x, y, diameter):
    return s3d.at(s3d.cylinder("Pad", diameter, ADDITION_DEPTH), x=x, y=y, z=DEPTH)

pads = [pad(x, y, diameter) for x, y, diameter in PAD_CIRCLES]
s3d.join(base, pads)