import sand3d as s3d
import math
PIPE_LENGTH = 80.0
PIPE_OUTER_RADIUS = 20.0
WALL_THICKNESS = 2.0
CONICAL_ANGLE_DEG = 5.0
FLANGE_THICKNESS = 5.0
FLANGE_RADIUS = 30.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 5.0
RIB_POSITION = 40.0
HOLE_DIA = 4.0
HOLE_RADIUS_OFFSET = 5.0
CENTRAL_HOLE_DIA = 8.0
CHAMFER_ANGLE_DEG = 10.0
chamfer_distance = WALL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
ri_start = PIPE_OUTER_RADIUS - WALL_THICKNESS
ri_end = ri_start - PIPE_LENGTH * math.tan(math.radians(CONICAL_ANGLE_DEG))
end_outer_radius = PIPE_OUTER_RADIUS - chamfer_distance
end_inner_radius = ri_end + chamfer_distance
end_y = PIPE_LENGTH - chamfer_distance
pipe = s3d.revolve("Pipe", [(FLANGE_RADIUS, -FLANGE_THICKNESS), (PIPE_OUTER_RADIUS, 0), (PIPE_OUTER_RADIUS, end_y), (end_outer_radius, PIPE_LENGTH), (end_inner_radius, PIPE_LENGTH), (ri_end, end_y), (ri_start, 0)])
rib = s3d.at(s3d.box("Rib", RIB_WIDTH * 2, RIB_WIDTH, RIB_HEIGHT), x=PIPE_OUTER_RADIUS, z=RIB_POSITION)
s3d.join(pipe, rib)
s3d.transform(pipe, rx=-90, y=-FLANGE_THICKNESS)