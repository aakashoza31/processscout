import sand3d as s3d

KNOB_LENGTH = 50.0
BASE_DIAMETER = 30.0
TOP_DIAMETER = 20.0
TAPER_LENGTH = 30.0
CHAMFER_SIZE = 0.5
KNURL_DEPTH = 2.0
KNURL_WIDTH = 2.0
KNURL_COUNT = 12
THREAD_OUTER_DIA = 15.0
THREAD_PITCH = 4.0
THREAD_LENGTH = 20.0
THREAD_PROFILE_HEIGHT = 0.5
THREAD_PROFILE_BASE = 1.0

base_radius = BASE_DIAMETER / 2
top_radius = TOP_DIAMETER / 2
taper_start = KNOB_LENGTH - TAPER_LENGTH
shoulder_radius = base_radius + 2
shoulder_height = 5

section = [(shoulder_radius - CHAMFER_SIZE, 0), (shoulder_radius, CHAMFER_SIZE), (shoulder_radius, shoulder_height - CHAMFER_SIZE), (shoulder_radius - CHAMFER_SIZE, shoulder_height), (base_radius, shoulder_height), (base_radius, taper_start), (top_radius, KNOB_LENGTH), (THREAD_OUTER_DIA / 2, KNOB_LENGTH), (THREAD_OUTER_DIA / 2, 0)]
body = s3d.revolve("knob", section)
rib = s3d.box("knurl rib", KNURL_WIDTH, KNURL_DEPTH, KNURL_DEPTH)
ribs = s3d.at(rib, on=s3d.ring(KNURL_COUNT, base_radius + KNURL_DEPTH / 2))
ribs = s3d.transform(ribs, z=-KNURL_DEPTH / 2)
s3d.join(body, ribs)