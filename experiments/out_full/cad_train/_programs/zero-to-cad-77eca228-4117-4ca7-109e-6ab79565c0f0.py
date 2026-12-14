import sand3d as s3d
ARM_LENGTH = 35.0
ARM_WIDTH = 12.0
CENTRAL_WIDTH = 10.0
BASE_THICKNESS = 4.0
WEB_EXTRA_THICKNESS = 2.0
WEB_INSET = 1.5
HOLE_DIAMETER = 5.0
HOLE_MARGIN = 5.0
CHAMFER_DISTANCE = 0.4
RIB_THICKNESS = 2.5
RIB_WIDTH = 8.0
RIB_LENGTH = 12.0
hw = ARM_WIDTH / 2
hc = CENTRAL_WIDTH / 2
hal = ARM_LENGTH
outline = s3d.poly([(-hc, hal + hc), (-hw, hal + hc), (-hw, hc), (-(hal + hc), hc), (-(hal + hc), -hc), (-hw, -hc), (-hw, -(hal + hc)), (-hc, -(hal + hc)), (hc, -(hal + hc)), (hw, -(hal + hc)), (hw, -hc), (hal + hc, -hc), (hal + hc, hc), (hw, hc), (hw, hal + hc), (hc, hal + hc)], chamfer=CHAMFER_DISTANCE)
base = s3d.extrude("base", outline, BASE_THICKNESS)
web = s3d.extrude("web", s3d.offset(outline, -WEB_INSET), BASE_THICKNESS + WEB_EXTRA_THICKNESS)
s3d.join(base, web)
rib = s3d.box("rib", RIB_WIDTH, RIB_LENGTH, BASE_THICKNESS + RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(4, ARM_LENGTH - RIB_LENGTH / 2).turn(rz=90), z=-RIB_THICKNESS)
# Orient ribs radially so the long dimension follows the relevant arm
s3d.join(base, ribs)
hole_offset = ARM_LENGTH + hc - HOLE_MARGIN
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, hole_offset, start=90))