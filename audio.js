import {state} from './state.js';
let context, timer, index=0, token=0; const tune=[60,64,67,64,62,65,69,65,60,64,67,72,71,67,64,62];
export function stopSpeech(){token++;if('speechSynthesis'in window)window.speechSynthesis.cancel()}
export function speak(text,onBoundary){stopSpeech();if(!state.settings.narration||!('speechSynthesis'in window))return;const id=token;const u=new SpeechSynthesisUtterance(text);u.lang='en-US';u.rate=Number(state.settings.rate);u.volume=Number(state.settings.volume);if(onBoundary)u.onboundary=e=>{if(id===token)onBoundary(e.charIndex)};speechSynthesis.speak(u)}
function tone(note,volume=.04,duration=.85){if(!context)return;const t=context.currentTime,o=context.createOscillator(),g=context.createGain();o.type='sine';o.frequency.value=440*2**((note-69)/12);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(volume,t+.05);g.gain.exponentialRampToValueAtTime(.0001,t+duration);o.connect(g).connect(context.destination);o.start();o.stop(t+duration+.05)}
export function music(){if(!state.settings.music||document.hidden){stopMusic();return}try{context??=new (window.AudioContext||window.webkitAudioContext)();context.resume();if(!timer){const play=()=>tone(tune[index++%tune.length],Number(state.settings.musicVolume)*.16,1.3);play();timer=setInterval(play,1450)}}catch{}}
export function stopMusic(){clearInterval(timer);timer=null;context?.suspend()}
export function chime(){if(!state.settings.music||document.hidden)return;music();tone(72,.035,.6);setTimeout(()=>{if(!document.hidden)tone(76,.025,.6)},120)}
document.addEventListener('visibilitychange',()=>{if(document.hidden){stopSpeech();stopMusic()}else music()});
