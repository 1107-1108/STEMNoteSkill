function Emph(el)
  local s = pandoc.utils.stringify(el)
  if s:match("^%(%d+ marks%)$") then
    return pandoc.Span(el.content, pandoc.Attr("", {"marks"}))
  end
end

function Pandoc(doc)
  local blocks = doc.blocks
  local out = pandoc.Blocks({})
  local i = 1
  while i <= #blocks do
    local b = blocks[i]
    if b.t == "Header" and b.level == 3 and pandoc.utils.stringify(b.content):match("^Have a try") then
      b.attr.classes:insert("have-a-try")
      out:insert(b)
      local is_exam = pandoc.utils.stringify(b.content):match("Exam Type") ~= nil
      local inner = pandoc.Blocks({})
      i = i + 1
      while i <= #blocks and blocks[i].t ~= "Header" do
        inner:insert(blocks[i])
        i = i + 1
      end
      out:insert(pandoc.Div(inner, pandoc.Attr("", {is_exam and "exam-space" or "answer-box"})))
    else
      if b.t == "Header" then
        local heading = pandoc.utils.stringify(b.content)
        if heading:match("^Case") or heading:match("^Example") or heading:match("^Worked") then
          b.attr.classes:insert("worked-case")
        end
      end
      out:insert(b)
      i = i + 1
    end
  end
  doc.blocks = out
  return doc
end
