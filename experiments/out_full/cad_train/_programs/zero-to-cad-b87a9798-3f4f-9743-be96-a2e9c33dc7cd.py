import sand3d as s3d
import math

OUTER_FLAT_TO_FLAT = 80.0
PLATE_THICKNESS = 10.0
WALL_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = 6.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
CHAMFER_DISTANCE = 2.0
RIB_WIDTH = 8.0
RIB_LENGTH = 40.0
RIB_THICKNESS = 4.0

outer_radius = OUTER_FLAT_TO_FLAT / math.sqrt(3)
inner_radius = outer_radius - WALL_THICKNESS
outer_r = outer_radius / 2
inner_r = inner_radius / 2
a = CHAMFER_DISTANCE / outer_radius
b = CHAMFER_DISTANCE / inner_radius
outer_points = [(outer_r*(1-a),0),(outer_r*(0.5+a/2),outer_r*math.sqrt(3)/2*(1-a)),(outer_r*(0.5-a/2),outer_r*math.sqrt(3)/2),(outer_r*(-0.5+a/2),outer_r*math.sqrt(3)/2),(outer_r*(-0.5-a/2),outer_r*math.sqrt(3)/2*(1-a)),(-outer_r*(1-a),0),(-outer_r*(0.5+a/2),-outer_r*math.sqrt(3)/2*(1-a)),(-outer_r*(0.5-a/2),-outer_r*math.sqrt(3)/2),(outer_r*(0.5-a/2),-outer_r*math.sqrt(3)/2),(outer_r*(0.5+a/2),-outer_r*math.sqrt(3)/2*(1-a)),(outer_r*(1-a),0)]
inner_points = [(inner_r*(1-b),0),(inner_r*(0.5+b/2),inner_r*math.sqrt(3)/2*(1-b)),(inner_r*(0.5-b/2),inner_r*math.sqrt(3)/2),(inner_r*(-0.5+b/2),inner_r*math.sqrt(3)/2),(inner_r*(-0.5-b/2),inner_r*math.sqrt(3)/2*(1-b)),(-inner_r*(1-b),0),(-inner_r*(0.5+b/2),-inner_r*math.sqrt(3)/2*(1-b)),(-inner_r*(0.5-b/2),-inner_r*math.sqrt(3)/2),(inner_r*(0.5-b/2),-inner_r*math.sqrt(3)/2),(inner_r*(0.5+b/2),-inner_r*math.sqrt(3)/2*(1-b)),(inner_r*(1-b),0)]
plate = s3d.extrude("HexPlate", s3d.poly(outer_points), PLATE_THICKNESS)
inner = s3d.extrude("InnerHex", s3d.poly(inner_points), PLATE_THICKNESS)
s3d.cut(plate, inner)
slot_center_radius = OUTER_FLAT_TO_FLAT/2 - SLOT_WIDTH/2
slots = s3d.at(s3d.box("slots", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS+2), z=-1, on=s3d.ring(4, slot_center_radius))
s3d.cut(plate, slots)
rib_x = s3d.at(s3d.box("rib_x", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS), z=PLATE_THICKNESS-RIB_THICKNESS)
rib_y = s3d.at(s3d.box("rib_y", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=PLATE_THICKNESS-RIB_THICKNESS)
s3d.join(plate, rib_x, rib_y)