import sand3d as s3d

MAX_LEN = 100.0
END_DIA = 35.0
ROD_DIA = 20.0
SEAT_OUTER_DIA = 32.0
SEAT_INNER_DIA = 28.0
SEAT_LEN = 15.0
THREAD_DIA = 22.0
THREAD_LEN = 20.0
STEPS = 12
MOUNT_HOLE_DIA = 5.0
CHAMFER_DIST = 1.0

STEP_H = MAX_LEN / STEPS
ROD_END_Z = MAX_LEN - THREAD_LEN
rod = s3d.loft("Rod",
    s3d.at(s3d.polygon(STEPS, END_DIA), z=0),
    s3d.at(s3d.polygon(STEPS, END_DIA + (SEAT_OUTER_DIA - END_DIA) * STEP_H / SEAT_LEN), z=STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (2 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=2 * STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (3 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=3 * STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (4 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=4 * STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (5 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=5 * STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (6 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=6 * STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (7 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=7 * STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (8 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=8 * STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (9 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=9 * STEP_H),
    s3d.at(s3d.polygon(STEPS, SEAT_OUTER_DIA + (ROD_DIA - SEAT_OUTER_DIA) * (10 * STEP_H - SEAT_LEN) / (ROD_END_Z - SEAT_LEN)), z=10 * STEP_H),
    s3d.at(s3d.polygon(STEPS, ROD_DIA + (THREAD_DIA - ROD_DIA) * (11 * STEP_H - ROD_END_Z) / THREAD_LEN), z=11 * STEP_H),
    s3d.at(s3d.polygon(STEPS, THREAD_DIA), z=MAX_LEN))
seat_tool = s3d.loft("Seat tool",
    s3d.at(s3d.circle(SEAT_OUTER_DIA), z=SEAT_LEN * 0.4),
    s3d.at(s3d.circle(SEAT_INNER_DIA), z=SEAT_LEN * 0.9))
rod = s3d.cut(rod, seat_tool)
s3d.hole(rod, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, END_DIA * 0.5))
s3d.chamfer(rod, CHAMFER_DIST, edges="start")