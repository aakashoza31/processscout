import sand3d as s3d
LENGTH = 80.0
START_OUTER_RADIUS = 15.0
END_OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
RIB_COUNT = 6
RIB_THICKNESS = 0.8
RIB_HEIGHT = 2.0
CHAMFER_SIZE = 0.8

start_inner_radius = START_OUTER_RADIUS - WALL_THICKNESS
end_inner_radius = END_OUTER_RADIUS - WALL_THICKNESS
rib1 = LENGTH / (RIB_COUNT + 1)
rib2 = 2 * LENGTH / (RIB_COUNT + 1)
rib3 = 3 * LENGTH / (RIB_COUNT + 1)
rib4 = 4 * LENGTH / (RIB_COUNT + 1)
rib5 = 5 * LENGTH / (RIB_COUNT + 1)
rib6 = 6 * LENGTH / (RIB_COUNT + 1)
profile = [
    (START_OUTER_RADIUS - CHAMFER_SIZE, 0),
    (START_OUTER_RADIUS, CHAMFER_SIZE),
    (END_OUTER_RADIUS - CHAMFER_SIZE, LENGTH - CHAMFER_SIZE),
    (END_OUTER_RADIUS, LENGTH - CHAMFER_SIZE / 2),
    (END_OUTER_RADIUS - CHAMFER_SIZE, LENGTH),
    (end_inner_radius + CHAMFER_SIZE, LENGTH),
    (end_inner_radius, LENGTH - CHAMFER_SIZE),
    (end_inner_radius - (end_inner_radius - start_inner_radius) * CHAMFER_SIZE / LENGTH, LENGTH - CHAMFER_SIZE),
    (start_inner_radius + (end_inner_radius - start_inner_radius) * ((rib6 + RIB_HEIGHT) / LENGTH) - RIB_THICKNESS / 2, rib6 + RIB_HEIGHT),
    (start_inner_radius + (end_inner_radius - start_inner_radius) * ((rib6 + RIB_HEIGHT) / LENGTH) - RIB_THICKNESS / 2, rib6),
    (start_inner_radius + (end_inner_radius - start_inner_radius) * (rib6 / LENGTH), rib6),
    (start_inner_radius + CHAMFER_SIZE, CHAMFER_SIZE),
    (start_inner_radius + CHAMFER_SIZE, 0),
]
# Add the remaining rib steps in descending height order.
profile = [
    (START_OUTER_RADIUS - CHAMFER_SIZE, 0), (START_OUTER_RADIUS, CHAMFER_SIZE),
    (END_OUTER_RADIUS - CHAMFER_SIZE, LENGTH - CHAMFER_SIZE), (END_OUTER_RADIUS, LENGTH - CHAMFER_SIZE / 2),
    (END_OUTER_RADIUS - CHAMFER_SIZE, LENGTH), (end_inner_radius + CHAMFER_SIZE, LENGTH),
    (end_inner_radius, LENGTH - CHAMFER_SIZE),
    (end_inner_radius - (end_inner_radius-start_inner_radius)*CHAMFER_SIZE/LENGTH, LENGTH-CHAMFER_SIZE),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib6+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib6+RIB_HEIGHT),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib6+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib6),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*rib6/LENGTH, rib6),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib5+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib5+RIB_HEIGHT),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib5+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib5),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*rib5/LENGTH, rib5),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib4+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib4+RIB_HEIGHT),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib4+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib4),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*rib4/LENGTH, rib4),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib3+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib3+RIB_HEIGHT),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib3+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib3),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*rib3/LENGTH, rib3),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib2+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib2+RIB_HEIGHT),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib2+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib2),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*rib2/LENGTH, rib2),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib1+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib1+RIB_HEIGHT),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*(rib1+RIB_HEIGHT)/LENGTH-RIB_THICKNESS/2, rib1),
    (start_inner_radius + (end_inner_radius-start_inner_radius)*rib1/LENGTH, rib1),
    (start_inner_radius + CHAMFER_SIZE, CHAMFER_SIZE),
    (start_inner_radius + CHAMFER_SIZE, 0),
]
s3d.revolve("ParametricShell", profile)