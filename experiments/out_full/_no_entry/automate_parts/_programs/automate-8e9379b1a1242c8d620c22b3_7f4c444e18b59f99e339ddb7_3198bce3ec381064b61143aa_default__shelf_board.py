import math

import sand3d as s3d


def shelf_board_alone():
    b0 = shelf_board_body()
    return s3d.assembly("shelf_board_alone", b0)


def shelf_board_body():
    return s3d.group(
        "shelf_board_body",
        s3d.transform(shelf_board("shelf_board"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def shelf_board(name, w=711.2, d=234.95, t=25.4):
    board = s3d.extrude(name, s3d.rect(w, d, r=50.8), t, both=True)
    s3d.hole(board, 21.34, on=s3d.grid(2, 1, 558.8))
    return board
