import math

import sand3d as s3d


def water_bucket_alone():
    b0 = water_bucket_body()
    return s3d.assembly("water_bucket_alone", b0)


def water_bucket_body():
    return s3d.group(
        "water_bucket_body",
        s3d.transform(water_bucket("water_bucket"), x=0, y=0, z=131.19, rx=0, ry=0, rz=0),
    )


def water_bucket(name, d=262.38, length=368.3, bore=243.33, inside_length=349.25):
    shell = s3d.at(s3d.cylinder("outside", d, length), rx=90, y=length / 2)
    void = s3d.at(s3d.cylinder("inside", bore, inside_length), rx=90, y=165.1)
    s3d.cut(shell, void)
    return shell
