import sand3d as s3d
import math

BASE_RADIUS = 25.0
TOP_RADIUS = 15.0
HEIGHT = 30.0
PIN_RADIUS = 2.0
PIN_HEIGHT = 8.0
DOT_RADIUS = 2.0
DOT_HEIGHT = 2.0
DOT_CENTER_RADIUS = TOP_RADIUS - 4.0
CHAMFER_SIZE = 0.5

knob = s3d.revolve("Knob", [(BASE_RADIUS, 0), (TOP_RADIUS, HEIGHT), (PIN_RADIUS, HEIGHT + PIN_HEIGHT), (BASE_RADIUS, 0)])
dots = s3d.at(s3d.cylinder("dot", DOT_RADIUS * 2, DOT_HEIGHT * 2), on=s3d.ring(4, DOT_CENTER_RADIUS), z=HEIGHT - 0.01)
s3d.join(knob, dots)
s3d.chamfer(knob, CHAMFER_SIZE, edges="top", angle=30)