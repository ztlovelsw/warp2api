#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一配置管理
"""
import os

# ==================== 临时邮箱 API 配置 ====================
# 使用临时邮箱 API 获取验证链接
TEMP_EMAIL_API_URL = "https://mail.chatgpt.org.uk/api/get-emails"
TEMP_EMAIL_DOMAINS = [
    "14club.org.uk", "29thnewport.org.uk", "2ndwhartonscoutgroup.org.uk",
    "3littlemiracles.com", "aard.org.uk", "abrahampath.org.uk",
    "aiccministry.com", "allumhall.co.uk", "almiswelfare.org",
    "amyfalconer.co.uk", "avarthanas.org", "aylshamrotary.club",
    "bbfcharity.org", "birdsedgevillagehall.co.uk", "bodyofchristministries.co.uk",
    "bp-hall.co.uk", "brendansbridge.org.uk", "brentwoodmdc.org",
    "cade.org.uk", "caye.org.uk", "cccnoahsark.com",
    "cccvojc.org", "cementingfutures.org", "cephastrust.org",
    "chatgptuk.pp.ua", "christchurchandstgeorges.org", "christchurchsouthend.org.uk",
    "cketrust.org", "club106.org.uk", "cockertonmethodist.org.uk",
    "cok.org.uk", "counsellingit.org", "cumnorthampton.org",
    "cwetg.co.uk", "dormerhouseschool.co.uk", "dpmcharity.org",
    "e-quiparts.org.uk", "eapn-england.org", "educationossett.co.uk",
    "egremonttrust.org.uk", "email.gravityengine.cc", "engagefordevelopment.org",
    "f4jobseekers.org.uk", "flushingvillageclub.org.uk", "fordslane.org.uk",
    "freemails.pp.ua", "friendsofkms.org.uk", "gadshillplace.com",
    "goleudy.org.uk", "gospelassembly.org.uk", "gospelgeneration.org.uk",
    "gracesanctuary-rccg.co.uk", "gravityengine.cc", "greyhoundwalks.org.uk",
    "gyan-netra.com", "haslemerecfr.org.uk", "hfh4elderly.org",
    "hhe.org.uk", "hottchurch.org.uk", "huddsdeafcentre.org",
    "hvcrc.org", "ingrambreamishvalley.co.uk", "iqraacademy.org.uk",
    "iraniandsa.org", "kempsonplayers.org", "lbatrust.co.uk",
    "leicscoopband.co.uk", "lflct.org.uk", "living-water.org.uk",
    "lovecambodia.co.uk", "lutonsymphony.com", "macclesfieldmvc.org.uk",
    "mail.gravityengine.cc", "milnerinstitute.org", "mtdalmshouse.fitness",
    "musicatleamingtonhastings.co.uk", "neuaddowen.org.uk", "newdoorsproject.org",
    "newhoperelief.org", "newlifedorking.org.uk", "newlifefellowshipuk.com",
    "ngbotima.com", "nnrbc.org", "northboveymeadow.business",
    "ocgm.org.uk", "ofcinternational.org", "oughtibridgechapel.org.uk",
    "paulnormantrust.org", "pierre-angulaire.org", "pjm-trust.org",
    "pontfest.org.uk", "portsmouthchorus.org", "powysbarnowls.com",
    "ppedu.pp.ua", "rainbownews.org", "rawdhah.academy",
    "rccg-clf.org", "rccgvhr.org", "resthavencare.org.uk",
    "rhalmshouse.church", "rhydwilym.com", "riyo.org.uk",
    "rmtcweb.co.uk", "sanity-uk.org", "sawley-scouts.org.uk",
    "sbmen.org", "scrivenertrust.org", "sidneymichaelpoland.travel",
    "skmet.co.uk", "solwmi.org", "steptogetherdance.org.uk",
    "stmarysplaygroupbanbury.org", "stmichaelsflixton.co.uk", "svmc.org.uk",
    "tasmforvictory.com", "tatendatrust.org.uk", "thestuartfeakinstrust.com",
    "thewonderbus.org", "thurleighchurchestate.church", "tlcappealeastkent.co.uk",
    "tradamis.org", "trees-surrey.org.uk", "vision15.co.uk",
    "vpachurch.org", "westraintonjubileehall.org.uk", "weymouthdramaclub.co.uk",
    "wofmission.org", "wohbc.org.uk", "wordlifecentre.org",
    "wsmptfa.org.uk", "wyldegreenurc.org.uk", "xxmailedu.dpdns.org",
    "yetga.co.uk", "zawauk.org", "zumuntahassociationuk.org"
]

# ==================== 代理配置 ====================
# HTTP代理，用于常规请求
PROXY_URL = "http://127.0.0.1:7890"

# ==================== 账号池维护 (pool_maintenance.py) ====================
MIN_POOL_SIZE = 5  # 最小账号池大小
MAX_POOL_SIZE = 50  # 最大账号池大小
TOKEN_REFRESH_HOURS = 1  # Token刷新间隔（小时）
MAINTENANCE_CHECK_INTERVAL = 60  # 维护检查间隔（秒）

# ==================== 数据库配置 ====================
DATABASE_PATH = "warp_accounts.db"
DB_TIMEOUT = 10.0  # 数据库操作超时时间（秒）

# ==================== Firebase API 配置 ====================
FIREBASE_API_KEY = "AIzaSyBdy3O3S9hrdayLJxJ7mriBR4qgUaUygAs"
FIREBASE_API_KEYS = [
    FIREBASE_API_KEY
]

# ==================== 账号池服务 (pool_service.py) ====================
POOL_SERVICE_HOST = "0.0.0.0"
POOL_SERVICE_PORT = 8019
MAX_SESSION_DURATION = 30 * 60  # 会话最大持续时间（30分钟）

# ==================== 账号注册 (warp_register.py) ====================
TARGET_ACCOUNTS = 10000  # 目标账号数
MAX_CONCURRENT_REGISTER = 100  # 最大并发注册数
MAX_PROXY_RETRIES = 5  # 代理重试次数

# ==================== OpenAI兼容服务 (openai_compat.py) ====================
OPENAI_COMPAT_HOST = "127.0.0.1"
OPENAI_COMPAT_PORT = 8010

# ==================== Protobuf主服务 (server.py) ====================
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 8000

# ==================== 日志配置 ====================
LOG_LEVEL = "INFO"
LOG_FORMAT = '%(asctime)s - %(levelname)s - [%(processName)s] - %(message)s'