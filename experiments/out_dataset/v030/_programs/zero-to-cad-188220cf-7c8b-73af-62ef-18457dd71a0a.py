import sand3d as s3d
import math

PULLEY_OUTER_DIA = 80.0
PULLEY_INNER_DIA = 30.0
PULLEY_WIDTH = 20.0
RIB_BASE_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_TURNS = 3
THREAD_DIAMETER = 12.0
THREAD_LENGTH = 15.0
KEY_WIDTH = 8.0
KEY_DEPTH = 6.0
CHAMFER_SIZE = 1.0

pulley = s3d.at(s3d.cylinder("Pulley", PULLEY_OUTER_DIA, PULLEY_WIDTH), z=(THREAD_LENGTH - PULLEY_WIDTH) / 2 + PULLEY_WIDTH / 4)
s3d.hole(pulley, THREAD_DIAMETER)
insert = s3d.cylinder("Thread insert", THREAD_DIAMETER, THREAD_LENGTH)
s3d.join(pulley, insert)
slot = s3d.at(s3d.box("Key slot cutter", KEY_DEPTH, KEY_WIDTH, PULLEY_WIDTH + 2 * CHAMFER_SIZE), x=PULLEY_OUTER_DIA / 2 - KEY_DEPTH / 2, z=THREAD_LENGTH / 2 + PULLEY_WIDTH / 2 - (PULLEY_WIDTH + 2 * CHAMFER_SIZE) / 2)
s3d.cut(pulley, slot)
s3d.chamfer(pulley, CHAMFER_SIZE, angle=30)