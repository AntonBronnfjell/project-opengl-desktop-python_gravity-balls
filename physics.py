#!/usr/bin/python

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
from random import random
from tkinter import * #GUI
import sys

quantity = 20
rigidbody = 0.05
gravity = 9.8
time = 0.001
cor = 0.8  #Coeficient of restitution

balls = []
tm = 0.0
rotationModule = 0.0
maxPosition = 1.0 - rigidbody
minPosition = -1.0 + rigidbody
rotation = False


def init():
    global tm
    for i in range(quantity):
        p = [
            minPosition + random()*(maxPosition-minPosition),
            minPosition + random()*(maxPosition-minPosition),
            0.9]
        v = [
            -1.5 + random()*3.0,
            -1.5 + random()*3.0,
            -1.0 + random()*2.0]
        balls.append({'pos': p, 'vel': v})
    print(len(balls))

    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_DEPTH_TEST)
    glClearColor(1.0, 1.0, 1.0, 1.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60.0, 1.0, 1.0, 50.0)
    glTranslatef(0.0, 0.0, -3.5)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def update():
    global balls, gravity, time, maxPosition, minPosition, cor, rotation, rotationModule
    for ball in balls:
        ball['vel'][2] += -gravity*time
        ball['pos'][0] += ball['vel'][0]*time
        ball['pos'][1] += ball['vel'][1]*time
        ball['pos'][2] += ball['vel'][2]*time

        if (abs(ball['pos'][0]) >= maxPosition):
            ball['vel'][0] *= - cor
            if ball['pos'][0] < 0:
                ball['pos'][0] = minPosition
            else:
                ball['pos'][0] = maxPosition

        if (abs(ball['pos'][1]) >= maxPosition):
            ball['vel'][1] *= -cor
            if ball['pos'][1] < 0:
                ball['pos'][1] = minPosition
            else:
                ball['pos'][1] = maxPosition

        if (abs(ball['pos'][2]) >= maxPosition):
            ball['vel'][2] *= -cor
            if ball['pos'][2] < 0:
                ball['pos'][2] = minPosition
            else:
                ball['pos'][2] = maxPosition

    if rotation:
        rotationModule += 0.2
        if rotationModule > 360.0:
            rotationModule -= 360.0

    glutPostRedisplay()


def display():
    global balls, rotationModule
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glPushMatrix()
    glRotatef(rotationModule, 0.0, 1.0, 0.0)
    glRotatef(90.0, -1.0, 0.0, 0.0)
    glutWireCube(2.0)
    for ball in balls:
        glPushMatrix()
        glTranslatef(ball['pos'][0], ball['pos'][1], ball['pos'][2])
        glutSolidSphere(rigidbody, 50, 50)
        glPopMatrix()
    glPopMatrix()
    glutSwapBuffers()


def mouse(button, state, x, y):
    global rotation
    if button == GLUT_LEFT_BUTTON:
        rotation = not state
    elif button == GLUT_RIGHT_BUTTON:
        sys.exit(0)


if __name__ == '__main__':
    glutInit(())
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(500, 500)
    glutCreateWindow("Physics")
    glutDisplayFunc(display)
    glutIdleFunc(update)
    glutMouseFunc(mouse)
    init()
    glutMainLoop()
