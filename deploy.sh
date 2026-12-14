#!/bin/bash

uvicorn nginix:app --host 0.0.0.0 --port 8000 &
