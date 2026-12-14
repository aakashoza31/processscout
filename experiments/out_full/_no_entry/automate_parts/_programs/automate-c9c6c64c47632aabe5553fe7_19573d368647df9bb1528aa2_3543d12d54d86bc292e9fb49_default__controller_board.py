import math

import sand3d as s3d


def controller_board_alone():
    b0 = controller_board_body()
    return s3d.assembly("controller_board_alone", b0)


def controller_board_body():
    return s3d.group(
        "controller_board_body",
        s3d.transform(controller_board("controller_board"), x=0, y=0, z=0.83, rx=0, ry=0, rz=0),
    )


def controller_board(name, w=86, d=50, t=1.67, hole_d=3.2, inset=3):
    board = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(board, hole_d, on=s3d.grid(2, 2, w - 2 * inset, d - 2 * inset))
    return board
