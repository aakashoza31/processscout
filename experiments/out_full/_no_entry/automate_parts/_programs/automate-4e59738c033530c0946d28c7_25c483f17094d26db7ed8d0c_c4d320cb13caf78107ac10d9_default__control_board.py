import math

import sand3d as s3d


def control_board_alone():
    b0 = control_board_body()
    return s3d.assembly("control_board_alone", b0)


def control_board_body():
    return s3d.group(
        "control_board_body",
        s3d.transform(control_board("control_board"), x=0, y=0, z=29.07, rx=0, ry=0, rz=0),
    )


def control_board(name, w=87.13, d=18.83, h=58.13, t=1.6, socket_w=18, socket_h=13.1, pitch=2.54):
    board_w = w - 2.5
    board_h = h - 2.5
    board = s3d.extrude(name, s3d.rect(board_w, board_h, r=2.5), t, both=True)
    board = s3d.at(board, x=-1.25, y=-6.2, z=-1.25, rx=90)
    mounting_holes(board, board_h)
    sockets = s3d.at(
        usb_socket("usb", socket_w, d - 4, socket_h),
        on=s3d.grid(
            1, 2, 0, 18, on=s3d.Frame((w / 2 - socket_w / 2, 0.5, -11), normal=(0, -1, 0))
        ).turn(rx=90),
    )
    s3d.join(board, sockets)
    jack_w = 21.5
    jack = socket("network", jack_w, d - 2.4, 16.5, 2)
    back = s3d.at(
        s3d.extrude("jack_back", s3d.rect(3, d - 2.4), 16.5, both=True), x=-jack_w / 2 + 1.5
    )
    s3d.join(jack, back)
    s3d.at(jack, x=w / 2 - jack_w / 2, y=1.2, z=17)
    s3d.join(board, jack)
    header(board, pitch, -13.5, -25.1, -5.4, d)
    chip = s3d.at(s3d.extrude("processor", s3d.rect(14, 14), 1.4), rx=90, x=-9, y=-4, z=-2)
    s3d.join(board, chip)
    socket_top = s3d.extrude("display", s3d.rect(15.5, 7), 15)
    s3d.pocket(socket_top, s3d.rect(14, 5.5), depth=3, on=socket_top.face("top"))
    s3d.at(socket_top, x=-11, y=-1.9, z=h / 2 - 15)
    s3d.join(board, socket_top)
    small = s3d.extrude("power", s3d.rect(7, 4, r=1), 6)
    small = s3d.shell(small, 0.7, open="top")
    s3d.at(small, x=-35, y=-3.4, z=h / 2 - 6)
    s3d.join(board, small)
    components = s3d.at(
        s3d.extrude("surface_components", s3d.rect(2.5, 3), 2),
        on=s3d.grid(2, 2, 6, 5, on=s3d.Frame((-28, -5.4, 14), normal=(0, 1, 0))),
    )
    s3d.join(board, components)
    return board


def mounting_holes(board, h):
    return s3d.hole(
        board,
        2.8,
        on=s3d.grid(2, 2, 58, h - 6.5, on=s3d.Frame((-11.55, -5.4, -1.25), normal=(0, 1, 0))),
    )


def socket(name, w, d, h, wall):
    ob = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    return s3d.shell(ob, wall, open="+X")


def usb_socket(name, w, d, h):
    ob = socket(name, w, d, h, 0.5)
    back = s3d.at(s3d.extrude("back", s3d.rect(8, d), h, both=True), x=-w / 2 + 4)
    s3d.join(ob, back)
    tongues = s3d.at(
        s3d.extrude("tongue", s3d.rect(w, 2.7), h - 1, both=True), on=s3d.grid(1, 2, 0, 5)
    )
    s3d.join(ob, tongues)
    s3d.pocket(ob, s3d.slot(w - 6, 1), depth=1, on=s3d.grid(1, 3, 0, 3, on=s3d.bbox(ob, "+Y")))
    return ob


def header(board, pitch, x, z, y, d):
    base = s3d.at(
        s3d.extrude("header_base", s3d.rect(20 * pitch, 5), 2.5), rx=90, x=x, y=y + 2.5, z=z
    )
    s3d.join(board, base)
    pins = s3d.at(
        s3d.extrude("pin", s3d.rect(0.65, 0.65), d - 6, both=True),
        on=s3d.grid(20, 2, pitch, pitch, on=s3d.Frame((x, -3, z), normal=(0, 1, 0))),
    )
    s3d.join(board, pins)
