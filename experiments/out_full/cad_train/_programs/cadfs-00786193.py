import sand3d as s3d

BOARD_THICKNESS = 1.7
BOARD_HALF_LENGTH = 25.5
BOARD_HALF_WIDTH = 11.5
CORNER_RADIUS = 2.5
HOLE_RADIUS = 1.25
HOLE_X = 23.0
HOLE_Y = 9.0
JST_X0 = 11.0
JST_X1 = 19.0
JST_Y0 = -11.5
JST_Y1 = -5.5
JST_HEIGHT = 5.56
BLE_X0 = -25.5
BLE_X1 = -7.4
BLE_Y0 = -5.0
BLE_Y1 = 5.0
BLE_HEIGHT = 3.05
USB_X0 = 19.9
USB_X1 = 25.5
USB_Y0 = -3.9
USB_Y1 = 3.9
USB_HEIGHT = 2.71

board = s3d.extrude("Board", s3d.rect(2 * BOARD_HALF_LENGTH, 2 * BOARD_HALF_WIDTH, r=CORNER_RADIUS), BOARD_THICKNESS)
jst = s3d.at(s3d.box("JST", JST_X1 - JST_X0, JST_Y1 - JST_Y0, JST_HEIGHT + 0.01), x=(JST_X0 + JST_X1) / 2, y=(JST_Y0 + JST_Y1) / 2, z=BOARD_THICKNESS - 0.01)
ble = s3d.at(s3d.box("BLE", BLE_X1 - BLE_X0, BLE_Y1 - BLE_Y0, BLE_HEIGHT + 0.01), x=(BLE_X0 + BLE_X1) / 2, y=(BLE_Y0 + BLE_Y1) / 2, z=BOARD_THICKNESS - 0.01)
usb = s3d.at(s3d.box("USB", USB_X1 - USB_X0, USB_Y1 - USB_Y0, USB_HEIGHT + 0.01), x=(USB_X0 + USB_X1) / 2, y=(USB_Y0 + USB_Y1) / 2, z=BOARD_THICKNESS - 0.01)
s3d.join(board, jst, ble, usb)
s3d.hole(board, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))