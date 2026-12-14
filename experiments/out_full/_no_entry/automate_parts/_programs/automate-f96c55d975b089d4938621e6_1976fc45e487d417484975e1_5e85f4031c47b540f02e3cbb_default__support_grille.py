import math

import sand3d as s3d


def support_grille_alone():
    b0 = support_grille_body()
    return s3d.assembly("support_grille_alone", b0)


def support_grille_body():
    return s3d.group(
        "support_grille_body",
        s3d.transform(support_grille("support_grille"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def support_grille(name, w=1016, d=825.5, h=38.1):
    rib = 9.5
    edge = 12.4
    nx = 9
    ny = 7
    px = (w - 2 * edge - rib) / nx
    py = (d - 2 * edge - rib) / ny
    clear_x = px - rib
    clear_y = py - rib
    frame = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    openings = s3d.at(
        s3d.extrude("opening", s3d.rect(clear_x, clear_y), h + 2, both=True),
        on=s3d.grid(nx, ny, px, py),
    )
    s3d.cut(frame, openings)
    return frame
