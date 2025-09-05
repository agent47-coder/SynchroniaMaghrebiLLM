import { ConnectButton } from '@rainbow-me/rainbowkit'
import { useEffect, useState } from 'react'

export default function App(){
  const [state, setState] = useState<any>(null)

  useEffect(()=>{
    fetch('http://127.0.0.1:8765/state')
      .then(r=>r.json()).then(setState).catch(()=>setState({error:'API down'}))
  },[])

  return (
    <div style={{maxWidth:760, margin:'40px auto', padding:'0 16px'}}>
      <div style={{display:'flex',justifyContent:'space-between',alignItems:'center'}}>
        <h2 style={{color:'#00ff88'}}>Ana Interchain</h2>
        <ConnectButton />
      </div>
      <div className="card" style={{marginTop:16}}>
        <div className="label">Etat du coffre</div>
        <pre>{JSON.stringify(state, null, 2)}</pre>
      </div>
      <div style={{marginTop:16,display:'flex',gap:12}}>
        <button className="btn" onClick={async()=>{
          const r = await fetch('http://127.0.0.1:8765/advice').then(r=>r.json())
          alert(JSON.stringify(r,null,2))
        }}>Demander conseil IA</button>
      </div>
    </div>
  )
}
