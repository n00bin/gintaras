"""Used by output/suite_all.sh (PYTHONPATH): the checks' little web servers keep connections open and reuse them. Without it every page load
opens over 100 connections, Windows keeps each one's port reserved for minutes, and with many checks at once it runs out (16,384): a script then
fails to load and a check fails for no reason of its own ("LANG is not defined")."""
import http.server
http.server.SimpleHTTPRequestHandler.protocol_version = 'HTTP/1.1'
http.server.HTTPServer.request_queue_size = 128
