import sand3d as s3d
import math

CANISTER_HEIGHT = 80.0
BOTTOM_OUTER_DIA = 60.0
TOP_OUTER_DIA = 50.0
WALL_THICKNESS = 3.0
INLET_PORT_DIA = 12.0
OUTLET_PORT_DIA = 12.0
INLET_LENGTH = 20.0
OUTLET_LENGTH = 20.0
THREAD_PITCH = 3.0
THREAD_DEPTH = 1.0
CHAMFER_SIZE = 0.5
NUM_STEPS = 8

canister = s3d.revolve("Canister", [(0, 0), (BOTTOM_OUTER_DIA / 2, 0), (TOP_OUTER_DIA / 2, CANISTER_HEIGHT), (0, CANISTER_HEIGHT)])
cavity = s3d.revolve("InnerCavity", [(0, 0), (BOTTOM_OUTER_DIA / 2 - WALL_THICKNESS, 0), (TOP_OUTER_DIA / 2 - WALL_THICKNESS, CANISTER_HEIGHT), (0, CANISTER_HEIGHT)])
s3d.cut(canister, cavity)
s3d.chamfer(canister, CHAMFER_SIZE, edges="rim", angle=20.0)

inlet = s3d.at(s3d.cylinder("InletHole", INLET_PORT_DIA, INLET_LENGTH), x=BOTTOM_OUTER_DIA / 2 - WALL_THICKNESS / 2 + INLET_LENGTH / 2, z=CANISTER_HEIGHT / 3, ry=90)
outlet = s3d.at(s3d.cylinder("OutletHole", OUTLET_PORT_DIA, OUTLET_LENGTH), x=-(TOP_OUTER_DIA / 2 - WALL_THICKNESS / 2) - OUTLET_LENGTH / 2, z=2 * CANISTER_HEIGHT / 3, ry=90)
s3d.cut(canister, inlet, outlet)