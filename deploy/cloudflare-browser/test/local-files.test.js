import test from 'node:test';import assert from 'node:assert/strict';
import {validateLocalFiles} from '../local-files.js';
const file=(size,header='GGUF')=>({size,slice:()=>new Blob([header])});
test('Missing local files never silently trigger downloads',async()=>{await assert.rejects(()=>validateLocalFiles(null,null),/هر دو فایل/)});
test('Incomplete or split files are rejected',async()=>{await assert.rejects(()=>validateLocalFiles(file(100),file(2309728)),/اندازه/)});
test('GGUF headers checked',async()=>{await assert.rejects(()=>validateLocalFiles(file(396704608,'BAD!'),file(2309728)),/GGUF/)});
test('Expected full-size file objects accepted without reading core into memory',async()=>{const core=file(396704608),critic=file(2309728);const result=await validateLocalFiles(core,critic);assert.equal(result.core,core);assert.equal(result.critic,critic)});
