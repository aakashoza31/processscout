import sand3d as s3d

CAP_OUTER_RADIUS = 45.0
CAP_HEIGHT = 30.0
INNER_SEAL_RADIUS = 20.0
WALL_THICKNESS = 2.5
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 12.0
GROOVE_RADIUS = INNER_SEAL_RADIUS + 1.5
GROOVE_DEPTH = 1.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 35.0
MOUNT_HOLE_COUNT = 4
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0
CHAMFER_SIZE = 1.0

inner_top_radius = CAP_OUTER_RADIUS - WALL_THICKNESS
cutter_extra_depth = WALL_THICKNESS
inner_cavity_height = CAP_HEIGHT - WALL_THICKNESS
cap = s3d.cone("cap", INNER_SEAL_RADIUS * 2, CAP_HEIGHT, d2=CAP_OUTER_RADIUS * 2)
cavity = s3d.at(s3d.cone("inner cavity", (INNER_SEAL_RADIUS - WALL_THICKNESS) * 2, inner_cavity_height + cutter_extra_depth, d2=inner_top_radius * 2), z=-cutter_extra_depth)
s3d.cut(cap, cavity)
boss = s3d.cylinder("central boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(cap, boss)
mount_frames = s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS, on=s3d.Frame((0, 0, CAP_HEIGHT)))
s3d.hole(cap, MOUNT_HOLE_DIA, on=mount_frames, depth=WALL_THICKNESS + cutter_extra_depth)

def rib(on):
    piece = s3d.extrude("reinforcement rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS)
    return s3d.at(piece, on=on, z=CAP_HEIGHT / 2)

ribs = [rib(frame) for frame in s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS)]
s3d.join(cap, ribs)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top", angle=25)