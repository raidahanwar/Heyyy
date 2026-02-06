#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Feb  7 00:39:47 2026

@author: raidah
"""

import base64
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="💌", page_icon="💖", layout="centered")

NAME = "Ahnukinsss"
TITLE = "Question of the day..."
YES_TEXT = "YES ❤️‍🔥"
NO_TEXT = "No, I want hoes"
YAY_TITLE = "YASSSSSSSS 🎉"
YAY_MSG = "ur stuck with me now 4ever an ever an ever 😌<br>(u can never say no to me. c u feb 14 ;>)"
PHOTO_FILE = "photo.jpg"  


def img_to_data_uri(filename: str) -> str:
    p = Path(__file__).parent / filename
    if not p.exists():
        return ""
    data = base64.b64encode(p.read_bytes()).decode("utf-8")
    return f"data:image/jpeg;base64,{data}"

photo_data_uri = img_to_data_uri(PHOTO_FILE)

html = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <style>
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial;
      background: background: #ffe6f1 !important;
    }
    .card {
      width: min(520px, 92vw);
      margin: 24px auto;
      bbackground: #fff5fa;
      border: 1px solid rgba(255, 150, 200, 0.35);
      border-radius: 20px;
      padding: 22px;
      text-align: center;
      box-shadow: 0 0 22px rgba(255, 59, 134, 0.22), 0 0 60px rgba(255, 59, 134, 0.12);
      position: relative;
      overflow: visible;
    }
    h1 {
      margin: 10px 0 14px;
      font-size: 1.6rem;
      color: #3a2a2a;
    }
    .sub {
      color: #6b5b5b;
      margin-bottom: 16px;
    }
    .arena {
      position: relative;
      height: 190px;
      border-radius: 16px;
      background: rgba(255, 230, 241, 0.35);
      border: 1px dashed rgba(255, 150, 200, 0.45);
      display: grid;
      place-items: center;
      margin: 14px 0 6px;
    }
    .btn {
      border: none;
      padding: 14px 22px;
      border-radius: 999px;
      font-weight: 800;
      font-size: 1rem;
      cursor: pointer;
      transition: transform 140ms ease;
      user-select: none;
    }
    .yes {
      background: #ff75aa;
      color: white;
    }
    .no {
      background: #f1f1f1;
      color: #333;
      box-shadow: 0 12px 25px rgba(0,0,0,0.08);
      position: absolute;
      left: 60%;
      top: 55%;
    }
    .hint {
      margin-top: 10px;
      font-size: 0.95rem;
      color: #6b5b5b;
    }
    .hidden { display: none; }
    img.photo {
      width: min(360px, 82vw);
      border-radius: 14px;
      margin: 12px auto 4px;
      display: block;
      box-shadow: 0 14px 40px rgba(0,0,0,0.12);
    }
    canvas {
      position: fixed;
      inset: 0;
      pointer-events: none;
    }
  </style>
</head>
<body>
  <canvas id="confetti"></canvas>

  <div class="card">
    <h1>__TITLE__</h1>

    <div id="ask">
      <h1 style="font-size:1.25rem;">__NAME__, will you be my Valentine? 💖</h1>

      <button class="btn yes" id="yesBtn">__YES_TEXT__</button>

      <div class="arena" id="arena">
        <div class="sub" id="boxText"></div>
        <button class="btn no" id="noBtn">__NO_TEXT__</button>
      </div>

    </div>

    <div id="yay" class="hidden">
      <h1>__YAY_TITLE__</h1>
      <div class="sub">__YAY_MSG__</div>
      __PHOTO_HTML__
      <button class="btn yes" id="againBtn" style="margin-top:10px;">Once More!</button>
    </div>
  </div>

  <script>
    const noBtn = document.getElementById("noBtn");
    const arena = document.getElementById("arena");
    const yesBtn = document.getElementById("yesBtn");
    const ask = document.getElementById("ask");
    const yay = document.getElementById("yay");
    const againBtn = document.getElementById("againBtn");
    const boxText = document.getElementById("boxText");

    let noCount = 0;
    const noPhrases = [
      "HAY! Why are you trying to chase the hoes (u'll never catch them) ",
      "Are you sure?",
      "Say WALLAH",
      "Okay but you didn't say -ulazeem",
      "Don’t break my heart 💔",
    ];

    function moveNo() {
      const rect = arena.getBoundingClientRect();
      const btn = noBtn.getBoundingClientRect();
      const pad = 10;

      const maxX = rect.width - btn.width - pad;
      const maxY = rect.height - btn.height - pad;

      const x = pad + Math.random() * Math.max(0, maxX);
      const y = pad + Math.random() * Math.max(0, maxY);

      noBtn.style.left = x + "px";
      noBtn.style.top = y + "px";
    }

    // Run away from the mouse
    noBtn.addEventListener("mouseenter", () => {
      noCount++;

      // keep button text always "No"
      noBtn.textContent = "__NO_TEXT__";

      // change the message inside the box instead
      const idx = Math.min(noCount - 1, noPhrases.length - 1);
      boxText.textContent = noPhrases[idx];

      moveNo();

      if (noCount >= 8) {
        noBtn.remove();
        boxText.textContent = "Hoes is not an option anymore 😌";
      }
    });

    // If they get close, still run
    arena.addEventListener("mousemove", (e) => {
      const b = noBtn.getBoundingClientRect();
      const dx = e.clientX - (b.left + b.width/2);
      const dy = e.clientY - (b.top + b.height/2);
      const dist = Math.sqrt(dx*dx + dy*dy);
      if (dist < 90) moveNo();
    });

    yesBtn.addEventListener("click", () => {
      ask.classList.add("hidden");
      yay.classList.remove("hidden");
      startConfetti(260);
    });

    againBtn.addEventListener("click", () => {
      window.location.reload();
    });

    // Confetti
    const canvas = document.getElementById("confetti");
    const ctx = canvas.getContext("2d");
    function resize() {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    }
    window.addEventListener("resize", resize);
    resize();

    let pieces = [];
    let animId = null;

    function startConfetti(count) {
      pieces = [];
      for (let i=0; i<count; i++) {
        pieces.push({
          x: Math.random()*canvas.width,
          y: -20 - Math.random()*canvas.height*0.2,
          r: 4 + Math.random()*6,
          vx: -2 + Math.random()*4,
          vy: 2 + Math.random()*5,
          rot: Math.random()*Math.PI,
          vrot: -0.1 + Math.random()*0.2,
          hue: 320 + Math.random()*60
        });
      }
      if (animId) cancelAnimationFrame(animId);
      loop();
    }

    function loop() {
      ctx.clearRect(0,0,canvas.width,canvas.height);
      for (const p of pieces) {
        p.x += p.vx; p.y += p.vy; p.rot += p.vrot;
        ctx.save();
        ctx.translate(p.x,p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = `hsl(${p.hue} 90% 60%)`;
        ctx.fillRect(-p.r, -p.r, p.r*2, p.r*1.2);
        ctx.restore();
      }
      pieces = pieces.filter(p => p.y < canvas.height + 40);
      if (pieces.length) animId = requestAnimationFrame(loop);
    }

    moveNo();
  </script>
</body>
</html>
"""

photo_html = "<div class='sub'>(Add photo.jpg next to app.py to show a photo)</div>"
if photo_data_uri:
    photo_html = f"<img class='photo' src='{photo_data_uri}' alt='photo'/>"

html = (html
        .replace("__TITLE__", TITLE)
        .replace("__NAME__", NAME)
        .replace("__YES_TEXT__", YES_TEXT)
        .replace("__NO_TEXT__", NO_TEXT)
        .replace("__YAY_TITLE__", YAY_TITLE)
        .replace("__YAY_MSG__", YAY_MSG)
        .replace("__PHOTO_HTML__", photo_html)
)

components.html(html, height=900, scrolling=False)
