import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 60.0
FLANGE_THICKNESS = 12.0
BORE_DIAMETER = 20.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 22.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0

hex_radius = HEX_FLAT_TO_FLAT / (2 * math.sin(math.radians(60)))
flange = s3d.extrude("Flange", s3d.poly([
    (hex_radius - CHAMFER_DISTANCE / 2, CHAMFER_DISTANCE * math.sqrt(3) / 2),
    (hex_radius - CHAMFER_DISTANCE / 2, -CHAMFER_DISTANCE * math.sqrt(3) / 2),
    (hex_radius / 2 + CHAMFER_DISTANCE / 2, -hex_radius * math.sqrt(3) / 2 + CHAMFER_DISTANCE * math.sqrt(3) / 2),
    (hex_radius / 2 - CHAMFER_DISTANCE, -hex_radius * math.sqrt(3) / 2),
    (-hex_radius / 2 + CHAMFER_DISTANCE, -hex_radius * math.sqrt(3) / 2),
    (-hex_radius / 2 - CHAMFER_DISTANCE / 2, -hex_radius * math.sqrt(3) / 2 + CHAMFER_DISTANCE * math.sqrt(3) / 2),
    (-hex_radius + CHAMFER_DISTANCE / 2, -CHAMFER_DISTANCE * math.sqrt(3) / 2),
    (-hex_radius + CHAMFER_DISTANCE / 2, CHAMFER_DISTANCE * math.sqrt(3) / 2),
    (-hex_radius / 2 - CHAMFER_DISTANCE / 2, hex_radius * math.sqrt(3) / 2 - CHAMFER_DISTANCE * math.sqrt(3) / 2),
    (-hex_radius / 2 + CHAMFER_DISTANCE, hex_radius * math.sqrt(3) / 2),
    (hex_radius / 2 - CHAMFER_DISTANCE, hex_radius * math.sqrt(3) / 2),
    (hex_radius / 2 + CHAMFER_DISTANCE / 2, hex_radius * math.sqrt(3) / 2 - CHAMFER_DISTANCE * math.sqrt(3) / 2),
]), FLANGE_THICKNESS)
flange = s3d.at(flange, z=RIB_HEIGHT)
s3d.hole(flange, BORE_DIAMETER)
s3d.hole(flange, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=0))
rib_frames = [s3d.Frame((x, y, 0)) for x, y in [
    (-hex_radius + RIB_SPACING / 2, -RIB_SPACING / 2), (-hex_radius + RIB_SPACING / 2, RIB_SPACING / 2),
    (-hex_radius + 3 * RIB_SPACING / 2, -3 * RIB_SPACING / 2), (-hex_radius + 3 * RIB_SPACING / 2, -RIB_SPACING / 2), (-hex_radius + 3 * RIB_SPACING / 2, RIB_SPACING / 2), (-hex_radius + 3 * RIB_SPACING / 2, 3 * RIB_SPACING / 2),
    (-hex_radius + 5 * RIB_SPACING / 2, -3 * RIB_SPACING / 2), (-hex_radius + 5 * RIB_SPACING / 2, -RIB_SPACING / 2), (-hex_radius + 5 * RIB_SPACING / 2, RIB_SPACING / 2), (-hex_radius + 5 * RIB_SPACING / 2, 3 * RIB_SPACING / 2),
    (-hex_radius + 7 * RIB_SPACING / 2, -3 * RIB_SPACING / 2), (-hex_radius + 7 * RIB_SPACING / 2, -RIB_SPACING / 2), (-hex_radius + 7 * RIB_SPACING / 2, RIB_SPACING / 2), (-hex_radius + 7 * RIB_SPACING / 2, 3 * RIB_SPACING / 2),
]]
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=rib_frames)
s3d.join(flange, ribs)