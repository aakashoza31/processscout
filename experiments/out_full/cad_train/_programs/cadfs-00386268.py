import sand3d as s3d
import math

DISK_RADIUS = 50.8
DISK_CENTER_X = -14.97
DISK_CENTER_Y = 9.5
DEPTH = 25.4
LEFT_X = -48.35
INNER_LEFT_X = -37.13
INNER_RIGHT_X = 11.8
RIGHT_X = 25.04
BOTTOM_Y = -16.12
LOWER_STEP_Y = -2.88
SLOT_Y = 5.32
UPPER_STEP_Y = 16.98
TOP_Y = 26.77
DIAGONAL_X = -25.61
ARC_START_Y = 5.32
ARC_MID_X = -25.56
ARC_MID_Y = 17.95
ARC_END_Y = 23.02

A = (DIAGONAL_X, ARC_START_Y)
B = (ARC_MID_X, ARC_MID_Y)
C = (INNER_LEFT_X, ARC_END_Y)
DET = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]))
CX = ((A[0]**2 + A[1]**2) * (B[1] - C[1]) + (B[0]**2 + B[1]**2) * (C[1] - A[1]) + (C[0]**2 + C[1]**2) * (A[1] - B[1])) / DET
CY = ((A[0]**2 + A[1]**2) * (C[0] - B[0]) + (B[0]**2 + B[1]**2) * (A[0] - C[0]) + (C[0]**2 + C[1]**2) * (B[0] - A[0])) / DET
R = math.hypot(A[0] - CX, A[1] - CY)
START = math.degrees(math.atan2(A[1] - CY, A[0] - CX))
END0 = math.degrees(math.atan2(C[1] - CY, C[0] - CX))
MID = math.degrees(math.atan2(B[1] - CY, B[0] - CX))
END = END0 - 360 if (MID - START) % 360 > (END0 - START) % 360 else END0
BASE = s3d.at(s3d.cylinder("Disk", 2 * DISK_RADIUS, DEPTH), x=0, y=0)
PROFILE = s3d.poly([
    (LEFT_X - DISK_CENTER_X, BOTTOM_Y - DISK_CENTER_Y),
    (INNER_LEFT_X - DISK_CENTER_X, BOTTOM_Y - DISK_CENTER_Y),
    (INNER_LEFT_X - DISK_CENTER_X, LOWER_STEP_Y - DISK_CENTER_Y),
    (INNER_RIGHT_X - DISK_CENTER_X, LOWER_STEP_Y - DISK_CENTER_Y),
    (INNER_RIGHT_X - DISK_CENTER_X, BOTTOM_Y - DISK_CENTER_Y),
    (RIGHT_X - DISK_CENTER_X, BOTTOM_Y - DISK_CENTER_Y),
    (RIGHT_X - DISK_CENTER_X, UPPER_STEP_Y - DISK_CENTER_Y),
    (INNER_RIGHT_X - DISK_CENTER_X, UPPER_STEP_Y - DISK_CENTER_Y),
    (INNER_RIGHT_X - DISK_CENTER_X, SLOT_Y - DISK_CENTER_Y),
    (INNER_LEFT_X - DISK_CENTER_X, SLOT_Y - DISK_CENTER_Y),
    s3d.arc(center=(CX - DISK_CENTER_X, CY - DISK_CENTER_Y), r=R, start=START, end=END),
    (INNER_LEFT_X - DISK_CENTER_X, TOP_Y - DISK_CENTER_Y),
    (LEFT_X - DISK_CENTER_X, TOP_Y - DISK_CENTER_Y),
])
CUTTER = s3d.extrude("opening", PROFILE, DEPTH + 2, on=s3d.Frame((0, 0, -1)))
s3d.cut(BASE, CUTTER)