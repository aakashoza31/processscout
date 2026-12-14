import sand3d as s3d
import math

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
POD_LENGTH = 40.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.0
CAVITY_WIDTH = 40.0
CAVITY_HEIGHT = 30.0
CAVITY_ARC_RADIUS = 8.0
HOLE_DIAMETER = 5.0
HOLE_EDGE_OFFSET = 10.0
CHAMFER_DISTANCE = 0.5

pod = s3d.extrude("Pod", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=FILLET_RADIUS), POD_LENGTH)
s3d.chamfer(pod, CHAMFER_DISTANCE, edges="bottom")
arc_half_chord = CAVITY_WIDTH / 2
arc_center_offset = (arc_half_chord ** 2 - CAVITY_ARC_RADIUS ** 2) / (2 * CAVITY_ARC_RADIUS)
arc_radius = math.sqrt(arc_half_chord ** 2 + arc_center_offset ** 2)
arc_center_x = -OUTER_WIDTH / 2 + WALL_THICKNESS + CAVITY_WIDTH / 2
arc_center_y = -OUTER_HEIGHT / 2 + WALL_THICKNESS + CAVITY_HEIGHT - arc_center_offset
arc_start = math.degrees(math.atan2(CAVITY_HEIGHT - CAVITY_ARC_RADIUS - arc_center_offset, arc_half_chord))
arc_end = 180 - arc_start
cavity_profile = s3d.poly([(-OUTER_WIDTH / 2 + WALL_THICKNESS, -OUTER_HEIGHT / 2 + WALL_THICKNESS), (-OUTER_WIDTH / 2 + WALL_THICKNESS + CAVITY_WIDTH, -OUTER_HEIGHT / 2 + WALL_THICKNESS), (-OUTER_WIDTH / 2 + WALL_THICKNESS + CAVITY_WIDTH, -OUTER_HEIGHT / 2 + WALL_THICKNESS + CAVITY_HEIGHT - CAVITY_ARC_RADIUS), s3d.arc(center=(arc_center_x, arc_center_y), r=arc_radius, start=arc_start, end=arc_end)])
cavity = s3d.extrude("Cavity", cavity_profile, POD_LENGTH)
s3d.cut(pod, cavity)
left_face = s3d.Frame(origin=(-OUTER_WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
hole_frames = [left_face.move(y=0, z=WALL_THICKNESS + HOLE_EDGE_OFFSET), left_face.move(y=0, z=OUTER_HEIGHT - WALL_THICKNESS - HOLE_EDGE_OFFSET)]
s3d.hole(pod, HOLE_DIAMETER, on=hole_frames)
