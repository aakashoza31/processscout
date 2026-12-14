import sand3d as s3d
OVERALL_WIDTH = 2950
OVERALL_DEPTH = 1200
BASE_THICKNESS = 25
WELL_MARGIN = 100

def hollow_step(name, width, depth, height, x, y):
    step = s3d.box(name, width, depth, height)
    well = s3d.box(name + " well", width - 2 * WELL_MARGIN, depth - 2 * WELL_MARGIN, height + 1)
    step = s3d.cut(step, well)
    return s3d.at(step, x=x, y=y, z=BASE_THICKNESS)

base = s3d.box("base", OVERALL_WIDTH, OVERALL_DEPTH, BASE_THICKNESS)
steps = [
    hollow_step("step 1", 600, 600, 400, 1175, 300),
    hollow_step("step 2", 600, 600, 600, 575, 300),
    hollow_step("step 3", 900, 600, 800, -175, 300),
    hollow_step("step 4", 850, 1200, 1000, -1050, 0),
    hollow_step("step 5", 600, 600, 200, 1175, -300),
]
s3d.join(base, steps)