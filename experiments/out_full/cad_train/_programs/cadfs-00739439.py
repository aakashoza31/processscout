import sand3d as s3d

OVERALL_WIDTH = 76.2
OVERALL_HEIGHT = 76.2
PLATE_THICKNESS = 1.27
RAIL_HEIGHT = 2.54
SLOT_HEIGHT = 5.08
SIDE_MARGIN = 6.35
LEFT_WEB_WIDTH = 31.75
RIGHT_WEB_X = 44.72
PITCH = 7.62

plate = s3d.extrude("Slotted plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), PLATE_THICKNESS)
# Remove the alternating open slots through the thin plate.
slots = s3d.extrude("slots", s3d.rect(1, 1), PLATE_THICKNESS)
s3d.delete(slots)