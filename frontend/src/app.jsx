import React, {useState} from 'react'
import StockChart from './components/StockChart'

export default function App(){
  const [ticker, setTicker] = useState('AAPL')
  return (
    <div style={{padding:20,fontFamily:'sans-serif'}}>
      <h2>Stock Advisor — MVP</h2>
      <div>
        <input value={ticker} onChange={e=>setTicker(e.target.value.toUpperCase())} />
        <button onClick={()=>{}}>Go</button>
      </div>
      <StockChart ticker={ticker} />
    </div>
  )
}