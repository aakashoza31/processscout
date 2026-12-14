import math

import sand3d as s3d


def flanged_sleeve_alone():
    b0 = flanged_sleeve_body()
    return s3d.assembly("flanged_sleeve_alone", b0)


def flanged_sleeve_body():
    return s3d.group(
        "flanged_sleeve_body",
        s3d.transform(flanged_sleeve("flanged_sleeve"), x=0, y=0, z=125, rx=0, ry=0, rz=0),
    )


def flanged_sleeve(name, length=1155, bore=95, shaft=155, flange_width=250, flange_thickness=30):
    tube = s3d.transform(s3d.at(s3d.tube("sleeve", shaft, bore, length), rx=90), y=562.5)
    flange = s3d.transform(
        s3d.at(
            s3d.extrude(
                "flange", s3d.rect(flange_width, flange_width), flange_thickness, both=True
            ),
            rx=90,
        ),
        y=-577.5,
    )
    s3d.join(tube, flange)
    return tube
