components/UploadSelfie.tsx

'use client'

import { useRef, useState } from 'react'



export function UploadSelfie({ onChange }:{ onChange:(url:string)=>void }){

  const ref = useRef<HTMLInputElement>(null)

  const [preview, setPreview] = useState<string | null>(null)



  return (

    <div className="border rounded-2xl p-4 bg-white dark:bg-neutral-900">

      <div className="flex items-center justify-between">

        <div>

          <div className="font-medium">Selfie (optional)</div>

          <p className="text-sm text-neutral-500">Clear daylight photo for best undertone detection.</p>

        </div>

        <button

          onClick={()=>ref.current?.click()}

          className="px-3 py-2 text-sm rounded-lg border">

          Upload

        </button>

      </div>

      <input ref={ref} type="file" accept="image/*" hidden onChange={async (e)=>{

        const file = e.target.files?.[0]

        if (!file) return

        const localUrl = URL.createObjectURL(file)

        setPreview(localUrl)

        onChange(localUrl)



        // If your presign + receive are live, do this instead:

        // const sign = await fetch(API('/uploads/sign'), { method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({ filename:file.name, type:file.type }) })

        // const { url, fields, publicUrl } = await sign.json()

        // const form = new FormData(); Object.entries(fields).forEach(([k,v])=>form.append(k as string, v as string))

        // form.append('file', file)

        // await fetch(url, { method:'POST', body: form })

        // setPreview(publicUrl); onChange(publicUrl)

      }}/>

      {preview && (

        <img src={preview} alt="Selfie preview" className="mt-3 rounded-xl w-full max-h-64 object-cover"/>

      )}

    </div>

  )

}

