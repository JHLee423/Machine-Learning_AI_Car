# -*- coding: utf-8 -*-


# Configuration
width = 320  # Video width requested from camera
height = 240  # Video height requested from camera

wheel = 0  #0:stop, 1:left, 2:strait, 3:right
recording = False

cnt = 0
outputDir = '/home/orangepi/autonomousCar/lesson4/data/'
currentDir = 'training'
file = ""
f = ''
fwriter = ''

Voicecontrol = False

AIcontrol = False
modelheight = -160 ###-130 ###-150 #-115 #-130 #-150 #-250 #-200

# training speed setting
maxturn_speed = 75
minturn_speed = 5  ###20  ###15
normal_speed_left = 25
normal_speed_right = 30
wheel_alignment_left = -10
wheel_alignment_right = 10


# testing speed setting(
ai_maxturn_speed = 90
ai_minturn_speed = 20
ai_normal_speed_left = 90
ai_normal_speed_right = 90




"""
    2022.04.11
    edit detail : wheel_alignment_left = 3 -> wheel_alignment_left = 0
    reason : 주행 시 이동방향이 오른쪽으로 쏠림
"""

"""
    edit detail : 전체적인 값 보정
"""