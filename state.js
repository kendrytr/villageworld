const KEY='learning-village-v1';
const initial=()=>({version:1,selected:null,profiles:{},settings:{narration:true,music:false,rate:.85,volume:.65,musicVolume:.10,reduced:false,captions:true}});
let data; try{data=JSON.parse(localStorage.getItem(KEY))||initial()}catch{data=initial()}
data={...initial(),...data,settings:{...initial().settings,...data.settings}};
export const state=data;
export function save(){try{localStorage.setItem(KEY,JSON.stringify(state));return true}catch{return false}}
export const profile=()=>state.profiles[state.selected];
export function createProfile(name){const id=globalThis.crypto?.randomUUID?.()||String(Date.now());state.profiles[id]={name:name.trim().slice(0,35)||'Little explorer',intro:false,step:0,records:{},activities:{},apples:0,plant:false,book:false};state.selected=id;save();return id}
export function record(id,hints=0){const p=profile();p.records[id]??={visits:0,hints:0};p.records[id].visits++;p.records[id].hints+=hints;p.records[id].last=new Date().toISOString();save()}
export function resetGuided(){const p=profile();p.step=0;delete p.activities.guided;save()}
export function eraseProfile(){delete state.profiles[state.selected];state.selected=Object.keys(state.profiles)[0]||null;save()}
