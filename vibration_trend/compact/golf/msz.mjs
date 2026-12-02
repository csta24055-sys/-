// size server: each stdin line is JSON [{path,text},...]; prints compressed size per line
import readline from 'node:readline';
import { weighFiles } from '../../tools/measure.mjs';
const rl = readline.createInterface({ input: process.stdin });
rl.on('line', l => { console.log(weighFiles(JSON.parse(l)).toFixed(3)); });
