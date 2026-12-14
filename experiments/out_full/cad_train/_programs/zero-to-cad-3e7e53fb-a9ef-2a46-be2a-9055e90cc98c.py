import sand3d as s3d
import math

KNOB_OUTER_DIAMETER = 60.0
WALL_THICKNESS = 4.0
TOP_RADIUS = 8.0
SHAFT_DIAMETER = 10.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 2.0
RIB_COUNT = 8
SLOT_LENGTH = 20.0
SLOT_WIDTH = 4.0
KNOB_HEIGHT = 30.0

outer_radius = KNOB_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
arc_radius = math.sqrt(20)
knob = s3d.revolve("Knob", [(inner_radius, 0), (inner_radius, KNOB_HEIGHT - TOP_RADIUS), s3d.arc(center=(outer_radius - 2, KNOB_HEIGHT - 4), r=arc_radius, start=-116.565051, end=296.565051), (outer_radius, 0)])
rib_cut = s3d.box("RibCut", RIB_WIDTH, RIB_HEIGHT, KNOB_HEIGHT + 2)
rib_cut = s3d.at(rib_cut, z=-1, on=s3d.ring(RIB_COUNT, inner_radius - RIB_WIDTH / 2 - 0.05))
s3d.cut(knob, rib_cut)
slot_cut = s3d.box("SlotCut", SLOT_WIDTH, SLOT_LENGTH, KNOB_HEIGHT + 2)
slot_cut = s3d.at(slot_cut, x=outer_radius - SLOT_WIDTH / 2, z=-1)
s3d.cut(knob, slot_cut)