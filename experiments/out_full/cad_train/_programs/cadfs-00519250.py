import sand3d as s3d

BAR_WIDTH = 10.0
BAR_HEIGHT = 40.0
BAR_LENGTH = 1500.0
BAR_OFFSET = 25.0
PIN_RADIUS = 5.0
PIN_LENGTH = 30.0
PIN_OFFSET = 25.0
PIN_SPACING = 180.0
FIRST_PIN_POSITION = 30.0
PIN_COUNT = 9

bar = s3d.at(s3d.box("Bar", BAR_LENGTH, BAR_WIDTH, BAR_HEIGHT), y=-BAR_WIDTH / 2)
pin_frames = s3d.grid(PIN_COUNT, 1, PIN_SPACING).move(y=-BAR_WIDTH / 2 + BAR_WIDTH - PIN_OFFSET + PIN_LENGTH / 2, z=BAR_HEIGHT / 2).turn(rx=90)
pins = s3d.at(s3d.cylinder("Pin", PIN_RADIUS * 2, PIN_LENGTH), on=pin_frames)
s3d.join(bar, pins)
