using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Data.SqlClient;
using System.Runtime.Serialization.Formatters.Binary;
using System.Text.RegularExpressions;
using System.IO;
using System.Xml;
using System.Data;
using System.Net;

namespace iICE_Edit_Rule_Parser
{
    class Export
    {
        Notifications iiceNotify = new Notifications();
        DataHandler iiceDataHandler = new DataHandler();

        #region Private Methods

        //Remove Control Characters
        private static string RemoveControlCharacters(string inString)
        {
            if (inString == null) return null;
            StringBuilder newString = new StringBuilder();
            char ch;
            for (int i = 0; i < inString.Length; i++)
            {
                ch = inString[i];
                if ((!char.IsControl(ch) && ch != '\x3f') || ch == '\x0a')
                {
                    newString.Append(ch);
                }

            }
            return newString.ToString();
        }

        // Object to Array
        private static byte[] ObjectToByteArray(Object obj)
        {
            if (obj == null)
                return null;
            BinaryFormatter bf = new BinaryFormatter();
            using (MemoryStream ms = new MemoryStream())
            {
                bf.Serialize(ms, obj);
                return ms.ToArray();

            }
        }


        #endregion

        #region Public Methods

        //Extract iICE Edit Rules
        public bool ExportEditRules(string env, bool sendEmail, string mydir)
        {
            //Notifications iiceNotify = new Notifications();
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);
            int i = 0;

            mydir += string.Format(@"\Rules\");
            Directory.CreateDirectory(mydir);
            Console.WriteLine("Pulling from: {0}", env);
            SqlDataReader myReader = null;

            string query2 = @"select ICEMAN.T19.OBJECT_ID, ICEMAN.T19.NAME, ICEMAN.T19.DESCRIPTION, ICEMAN.T19_2.OBJECT_ID, cast(cast(ICEMAN.T19_2.VALUE_OBJ as varbinary(max)) as varchar(max))
                                  from ICEMAN.T19 
                                  full outer join ICEMAN.T19_2
                                  on ICEMAN.T19.OBJECT_ID = ICEMAN.T19_2.OBJECT_ID
                                  where ICEMAN.T19.DELETED = 'N'
                                  order by ICEMAN.T19.NAME";
            SqlConnection myConnection = iiceDataHandler.myConn(env);
            myReader = iiceDataHandler.SQLReader(env, query2, myConnection);

            try
            {
                while (myReader.Read())
                {
                    string name = string.Empty;
                    string objectId = string.Empty;
                    string returntext = string.Empty;
                    //string mydir = string.Empty;
                    string fileName = string.Empty;
                    //returntext = System.Text.Encoding.UTF8.GetString(ObjectToByteArray(myReader[4]));
                    //returntext = System.Text.Encoding.ASCII.GetString(ObjectToByteArray(myReader[4]));
                    //returntext = RemoveControlCharacters(returntext);
                    returntext = myReader[4].ToString();

                    name = myReader[1].ToString().Replace(@"\", "").Replace(@"/", "" + " - " + myReader[0].ToString());

                    //string fileName = @"C:\iiceRules3\dev\" + name + ".py";             
                    //string fileName = string.Format(@"C:\iiceRules3\{0}\{1}.py", env, name);


                    //mydir = string.Format(@"C:\iiceRules_test_10\{0}\",env);

                    //Directory.CreateDirectory(mydir);

                    fileName = string.Format(@"{0}{1}.py", mydir, name);


                    System.IO.File.WriteAllText(fileName, returntext);

                    i++;
                }
                Console.WriteLine("{0} files have been exported", i);
                Console.WriteLine("Hvae finished running: {0}", methodName);

                iiceNotify.NotifySuccess(methodName, sendEmail, env);
                //closeSQLConn(myConnection);
                return true;
            }
            catch (Exception e)
            {
                Console.WriteLine("Error processing data: {0}", e);
                iiceNotify.NotifyFailure(methodName, e);
                //closeSQLConn(myConnection);
                return false;
                /* myConnection.Close(); */
            }
            /*myConnection.Close();*/



        }

        // Extract iICE Attributes
        public void ExportAttributes(string env, bool sendEmail, string mydir)
        {
            string Object_ID;
            string Name, query;
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);
            try
            {
                Console.WriteLine("Export iice Attributes is starting...");
                mydir += string.Format(@"\iAttributes\");
                Directory.CreateDirectory(mydir);
                Console.WriteLine("Pulling from: {0}", env);
                SqlConnection myConnection = iiceDataHandler.myConn(env);
                query = "SELECT * FROM ICEMAN.T19";
                SqlDataAdapter iiceattributes = new SqlDataAdapter(query, myConnection);
                DataTable iiceattrs = new DataTable();
                iiceattrs.TableName = "ICEMAN.T19";
                //myConnection.Open();
                iiceattributes.Fill(iiceattrs);

                if (iiceattrs == null)
                {
                    Console.WriteLine("Have finished running: {0}", methodName);
                    return;
                }
                int i = 0;

                foreach (DataRow row in iiceattrs.Rows)
                {
                    //Create a New DataTable that will store the results
                    DataTable dtOutput = new DataTable("dtOut");
                    //Clones the structure of the dtOutput DataTable as per the mtemplates, including all DataTable schemas and constraints.
                    dtOutput = iiceattrs.Clone();
                    //Add the Row(s) to the new datatable
                    dtOutput.Rows.Add(row.ItemArray);
                    //Get the Value of the Object ID Column of the new Datatable
                    Object_ID = dtOutput.Rows[0][0].ToString();
                    //Get the Value of the Name of the new Datatable
                    Name = dtOutput.Rows[0][1].ToString();
                    //Generate FileName
                    string filename = string.Format(@"{0}\{1}_{2}.xml", mydir, Object_ID, Name.Replace(@"/", @"_"));
                    //Create the FileStream to write with
                    System.IO.FileStream dtFileStream = new System.IO.FileStream(filename, System.IO.FileMode.Create);
                    //Create an XMLTextwriter with the filestream - Creates an instance of the XmlTextWriter class using the specified stream and encoding.
                    System.Xml.XmlTextWriter dtXmlWriter = new System.Xml.XmlTextWriter(dtFileStream, System.Text.Encoding.Unicode);
                    //Write to the file with the WriteXml Method - Writes the current data for the DataSet to the specified XmlWriter
                    dtOutput.WriteXml(dtXmlWriter);
                    i++;
                }

                iiceNotify.NotifySuccess(methodName, sendEmail, env);

            }
            catch (Exception e)
            {
                Console.WriteLine("Error processing data: {0}", e);
                //closeSQLConn(myConnection);
                //iiceNotify.NotifyFailure(methodName);
                iiceNotify.NotifyFailure(methodName, e);
                throw e;
            }
        }

        //Extract iICE Attribute Sets
        public bool ExportAttributeSets(string env, bool sendEmail, string mydir)
        {
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);

            SqlConnection myConnection = iiceDataHandler.myConn(env);
            try
            {
                //list of attribute sets

                SqlDataReader attributeSetReader = null;
                SqlDataReader attirbutesInSetReader = null;
                SqlDataReader rulesOnAttributesInSetReader = null;

                mydir += string.Format(@"\AttrSets\");
                Directory.CreateDirectory(mydir);


                string query = @"select ICEMAN.T20.ONTO_ID, ICEMAN.T20.NAME, ICEMAN.T20.DESCRIPTION, ICEMAN.T20.LAST_MOD_BY_USR_ID, ICEMAN.T37.NAME as USER_NAME, ICEMAN.T20.CREATED , ICEMAN.T20.UPDATED 
                                  from ICEMAN.T20
								  full outer join iceman.T37
								  on ICEMAN.T20.LAST_MOD_BY_USR_ID = ICEMAN.T37.USER_ID
                                  where ICEMAN.T20.DELETED = 'N'
                                  order by ICEMAN.T20.NAME";


                attributeSetReader = iiceDataHandler.SQLReader(env, query, myConnection);
                //all attributes and config for each set

                while (attributeSetReader.Read())
                {
                    string setID = attributeSetReader[0].ToString();


                    string queryAttrs = string.Format(@"SELECT  ICEMAN.T21.ONTO_ID, ICEMAN.T21.ATTR_ID ,ICEMAN.T01.NAME as ATTR_NAME ,ICEMAN.T21.MANDATORY,ICEMAN.T21.LOCKED,ICEMAN.T21.HIDDEN,ICEMAN.T21.FROZEN,ICEMAN.T21.DERIVATION,ICEMAN.T21.VALIDATION,ICEMAN.T21.DISPLAY_LENGTH,ICEMAN.T21.SEQ_NO, ICEMAN.T21.LAST_MOD_BY_USR_ID, ICEMAN.T37.NAME as USER_NAME , ICEMAN.T21.CREATED, ICEMAN.T21.UPDATED
                                            FROM  ICEMAN.t21
                                            FULL outer join ICEMAN.T01
                                            on ICEMAN.T21.ATTR_ID = ICEMAN.T01.ATTR_ID
                                            FULL outer join ICEMAN.t37
                                            on ICEMAN.T21.LAST_MOD_BY_USR_ID = ICEMAN.T37.USER_ID
                                            where ICEMAN.T21.ONTO_ID = '{0}'
                                            AND ICEMAN.T21.DELETED = 'N'
                                            ORDER BY ICEMAN.T01.NAME asc"
                                            , setID);
                    //SqlConnection myConnection2 = myConn(env);
                    SqlConnection myConnectionNew = iiceDataHandler.myConn(env);
                    attirbutesInSetReader = iiceDataHandler.SQLReader(env, queryAttrs, myConnectionNew);



                    string filePath = string.Empty;
                    string fileName = attributeSetReader[1] + " - " + attributeSetReader[0].ToString();



                    filePath = string.Format(@"{0}{1}.xml", mydir, fileName);
                    XmlWriterSettings xmlSettings = new XmlWriterSettings { Indent = true, /*NewLineOnAttributes = true*/ };
                    using (XmlWriter myXMLWriter = XmlWriter.Create(filePath, xmlSettings))
                    {
                        //myXMLWriter.Settings.Indent = true;
                        //myXMLWriter.Settings.NewLineOnAttributes = true;
                        myXMLWriter.WriteStartDocument();
                        myXMLWriter.WriteStartElement("Ontology");
                        myXMLWriter.WriteAttributeString("ID", attributeSetReader[0].ToString());
                        myXMLWriter.WriteAttributeString("Name", attributeSetReader[1].ToString());
                        myXMLWriter.WriteAttributeString("Description", attributeSetReader[2].ToString());
                        myXMLWriter.WriteAttributeString("LastModByUsrId", attributeSetReader[3].ToString());
                        myXMLWriter.WriteAttributeString("LastModByUsrName", attributeSetReader[4].ToString());
                        myXMLWriter.WriteAttributeString("Created", attributeSetReader[5].ToString());
                        myXMLWriter.WriteAttributeString("Updated", attributeSetReader[6].ToString());

                        while (attirbutesInSetReader.Read())
                        {
                            //ICEMAN.T21.ONTO_ID, ICEMAN.T21.ATTR_ID ,ICEMAN.T01.NAME as ATTR_NAME ,ICEMAN.T21.MANDATORY,ICEMAN.T21.LOCKED,
                            //ICEMAN.T21.HIDDEN,ICEMAN.T21.FROZEN,ICEMAN.T21.DERIVATION,ICEMAN.T21.VALIDATION,ICEMAN.T21.DISPLAY_LENGTH,
                            //ICEMAN.T21.SEQ_NO, ICEMAN.T21.LAST_MOD_BY_USR_ID, ICEMAN.T37.NAME as USER_NAME , ICEMAN.T21.CREATED, ICEMAN.T21.UPDATED

                            /*myXMLWriter.WriteStartElement("AttributeDetails");
                            myXMLWriter.WriteAttributeString("ID", attirbutesInSetReader[1].ToString());
                            myXMLWriter.WriteAttributeString("Name", attirbutesInSetReader[2].ToString());
                            myXMLWriter.WriteAttributeString("Mandatory", attirbutesInSetReader[3].ToString());
                            myXMLWriter.WriteAttributeString("Locked", attirbutesInSetReader[4].ToString());
                            myXMLWriter.WriteAttributeString("Hidden", attirbutesInSetReader[5].ToString());
                            myXMLWriter.WriteAttributeString("Frozen", attirbutesInSetReader[6].ToString());
                            myXMLWriter.WriteAttributeString("Derivation", attirbutesInSetReader[7].ToString());
                            myXMLWriter.WriteAttributeString("Validation", attirbutesInSetReader[8].ToString());
                            myXMLWriter.WriteAttributeString("DisplayLength", attirbutesInSetReader[9].ToString());
                            myXMLWriter.WriteAttributeString("SeqNo", attirbutesInSetReader[10].ToString());
                            myXMLWriter.WriteAttributeString("LastModByUsrId", attirbutesInSetReader[11].ToString());
                            myXMLWriter.WriteAttributeString("LastModByUsrName", attirbutesInSetReader[12].ToString());
                            myXMLWriter.WriteAttributeString("Created", attirbutesInSetReader[13].ToString());
                            myXMLWriter.WriteAttributeString("Updated", attirbutesInSetReader[14].ToString());
                            myXMLWriter.WriteEndElement(); */

                            string attrID = attirbutesInSetReader[1].ToString();

                            string queryRulesOnAttrs = string.Format(@"select A.ONTO_ID, A.ATTR_ID, B.NAME, A.TRIGGER_TYPE, A.EDIT_RULE_ID, C.NAME  from ICEMAN.ONTO_ATTR_EDIT_RULES as A
                                                        full outer join ICEMAN.t01 as B
                                                        on A.ATTR_ID = B.ATTR_ID
                                                        full outer join ICEMAN.T19 as C
                                                        on A.EDIT_RULE_ID = C.OBJECT_ID

                                                        where ONTO_ID = '{0}'
                                                        and a.ATTR_ID = '{1}'
                                                        order by 2
                                                        ", setID, attrID);

                            SqlConnection myConnectionRulesOnAttrs = iiceDataHandler.myConn(env);
                            rulesOnAttributesInSetReader = iiceDataHandler.SQLReader(env, queryRulesOnAttrs, myConnectionRulesOnAttrs);



                            myXMLWriter.WriteStartElement("AttributeDetails");
                            //myXMLWriter.WriteAttributeString("ID", attirbutesInSetReader[1].ToString());
                            myXMLWriter.WriteAttributeString("ID", attrID);
                            myXMLWriter.WriteAttributeString("Name", attirbutesInSetReader[2].ToString());

                            myXMLWriter.WriteStartElement("Mandatory");
                            myXMLWriter.WriteString(attirbutesInSetReader[3].ToString());
                            myXMLWriter.WriteEndElement();

                            myXMLWriter.WriteStartElement("Locked");
                            myXMLWriter.WriteString(attirbutesInSetReader[4].ToString());
                            myXMLWriter.WriteEndElement();


                            myXMLWriter.WriteStartElement("Hidden");
                            myXMLWriter.WriteString(attirbutesInSetReader[5].ToString());
                            myXMLWriter.WriteEndElement();

                            myXMLWriter.WriteStartElement("Frozen");
                            myXMLWriter.WriteString(attirbutesInSetReader[6].ToString());
                            myXMLWriter.WriteEndElement();

                            myXMLWriter.WriteStartElement("Derivation");
                            myXMLWriter.WriteString(attirbutesInSetReader[7].ToString());
                            myXMLWriter.WriteEndElement();

                            myXMLWriter.WriteStartElement("Validation");
                            myXMLWriter.WriteString(attirbutesInSetReader[8].ToString());
                            myXMLWriter.WriteEndElement();

                            myXMLWriter.WriteStartElement("DisplayLength");
                            myXMLWriter.WriteString(attirbutesInSetReader[9].ToString());
                            myXMLWriter.WriteEndElement();

                            /*myXMLWriter.WriteStartElement("SeqNo");
                            myXMLWriter.WriteString(attirbutesInSetReader[10].ToString());
                            myXMLWriter.WriteEndElement();

                            myXMLWriter.WriteStartElement("LastModByUsrId");
                            myXMLWriter.WriteString(attirbutesInSetReader[11].ToString());
                            myXMLWriter.WriteEndElement();

                            myXMLWriter.WriteStartElement("LastModByUsrName");
                            myXMLWriter.WriteString(attirbutesInSetReader[12].ToString());
                            myXMLWriter.WriteEndElement();

                            myXMLWriter.WriteStartElement("Created");
                            myXMLWriter.WriteString(attirbutesInSetReader[13].ToString());
                            myXMLWriter.WriteEndElement(); 

                            myXMLWriter.WriteStartElement("Updated");
                            myXMLWriter.WriteString(attirbutesInSetReader[14].ToString());
                            myXMLWriter.WriteEndElement();*/

                            myXMLWriter.WriteStartElement("RulesConfigured");

                            while (rulesOnAttributesInSetReader.Read())
                            {
                                myXMLWriter.WriteStartElement("Rule");
                                myXMLWriter.WriteAttributeString("Id", rulesOnAttributesInSetReader[4].ToString());
                                myXMLWriter.WriteAttributeString("Name", rulesOnAttributesInSetReader[5].ToString());
                                myXMLWriter.WriteAttributeString("Trigger", rulesOnAttributesInSetReader[3].ToString());
                                myXMLWriter.WriteEndElement();

                            }
                            myXMLWriter.WriteEndElement();
                            iiceDataHandler.closeSQLConn(myConnectionRulesOnAttrs);

                            myXMLWriter.WriteEndElement();

                        }

                        myXMLWriter.WriteEndElement();
                        myXMLWriter.WriteEndDocument();

                        myXMLWriter.Close();
                        iiceDataHandler.closeSQLConn(myConnectionNew);
                    }

                }


                //write to XML
                iiceDataHandler.closeSQLConn(myConnection);

                Console.WriteLine("Have finished running: {0}", methodName);
                iiceNotify.NotifySuccess(methodName, sendEmail, env);
                return true;
            }
            catch (Exception e)
            {
                Console.WriteLine("Error processing data: {0}", e);
                //closeSQLConn(myConnection);
                iiceNotify.NotifyFailure(methodName, e);
                throw e;
            }
        }

        //Extract iICE Mercury Templates
        public void ExportMercuryTemplates(string env, bool sendEmail, string mydir)
        {
            string ID;
            string Name, query;
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);
            try
            {
                Console.WriteLine("Export Mercury Templates is starting...");
                mydir += string.Format(@"\iMercuryTemplates\");
                Directory.CreateDirectory(mydir);
                Console.WriteLine("Pulling from: {0}", env);
                SqlConnection myConnection = iiceDataHandler.myConn(env);
                query = "SELECT * FROM ICEMAN.MERCURY_TEMPLATE";
                SqlDataAdapter mercurytemplates = new SqlDataAdapter(query, myConnection);
                DataTable mtemplates = new DataTable();
                mtemplates.TableName = "ICEMAN.MERCURY_TEMPLATE";
                //myConnection.Open();
                mercurytemplates.Fill(mtemplates);

                if (mtemplates == null)
                {
                    Console.WriteLine("Have finished running: {0}", methodName);
                    return;
                }
                int i = 0;

                foreach (DataRow row in mtemplates.Rows)
                {
                    //Create a New DataTable that will store the results
                    DataTable dtOutput = new DataTable("dtOut");
                    //Clones the structure of the dtOutput DataTable as per the mtemplates, including all DataTable schemas and constraints.
                    dtOutput = mtemplates.Clone();
                    //Add the Row(s) to the new datatable
                    dtOutput.Rows.Add(row.ItemArray);
                    //Get the Value of the ID Column of the new Datatable
                    ID = dtOutput.Rows[0][0].ToString();
                    //Get the Value of the Name of the new Datatable
                    Name = dtOutput.Rows[0][8].ToString();
                    //Generate FileName
                    string filename = string.Format(@"{0}\MercuryScripts_{1}_{2}.xml", mydir, ID, Name);
                    //Create the FileStream to write with
                    System.IO.FileStream dtFileStream = new System.IO.FileStream(filename, System.IO.FileMode.Create);
                    //Create an XMLTextwriter with the filestream - Creates an instance of the XmlTextWriter class using the specified stream and encoding.
                    System.Xml.XmlTextWriter dtXmlWriter = new System.Xml.XmlTextWriter(dtFileStream, System.Text.Encoding.Unicode);
                    //Write to the file with the WriteXml Method - Writes the current data for the DataSet to the specified XmlWriter
                    dtOutput.WriteXml(dtXmlWriter);
                    i++;
                }
                iiceNotify.NotifySuccess(methodName, sendEmail, env);

            }
            catch (Exception e)
            {
                Console.WriteLine("Error processing data: {0}", e);
                iiceNotify.NotifyFailure(methodName, e);
                //closeSQLConn(myConnection);
                //iiceNotify.NotifyFailure(methodName);

                throw e;
            }
        }

        //Extract Mercury Scripts
        public void ExportMercuryScripts(string env, bool sendEmail, string mydir)
        {
            string ID, Name, query;
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);
            try
            {
                Console.WriteLine("Export Mercury Scripts is starting...");
                mydir += string.Format(@"\iMercuryScripts\");
                Directory.CreateDirectory(mydir);
                Console.WriteLine("Pulling from: {0}", env);
                SqlConnection myConnection = iiceDataHandler.myConn(env);
                query = "SELECT * FROM ICEMAN.MERCURY_SCRIPT";
                SqlDataAdapter mercuryscripts = new SqlDataAdapter(query, myConnection);
                DataTable mscripts = new DataTable();
                mscripts.TableName = "ICEMAN.MERCURY_SCRIPT";
                //myConnection.Open();
                mercuryscripts.Fill(mscripts);
                if (mscripts == null)
                {
                    Console.WriteLine("Have finished running: {0}", methodName);
                    return;
                }
                int i = 0;
                foreach (DataRow row in mscripts.Rows)
                {
                    //Create a New DataTable that will store the results
                    DataTable dtOutput = new DataTable("dtOut");
                    //Clones the structure of the dtOutput DataTable as per the mscripts, including all DataTable schemas and constraints.
                    dtOutput = mscripts.Clone();
                    //Add the Row(s) to the new datatable
                    dtOutput.Rows.Add(row.ItemArray);
                    //Get the Value of the ID Column of the Current Row of the new Datatable
                    ID = dtOutput.Rows[0][0].ToString();
                    //Get the Value of the Name Column of the Current Row of the new Datatable
                    Name = dtOutput.Rows[0][5].ToString();
                    //Generate FileName
                    string filename = string.Format(@"{0}\MercuryScripts_{1}_{2}.xml", mydir, ID, Name);
                    //Create the FileStream to write with
                    System.IO.FileStream dtFileStream = new System.IO.FileStream(filename, System.IO.FileMode.Create);
                    //Create an XMLTextwriter with the filestream - Creates an instance of the XmlTextWriter class using the specified stream and encoding.
                    System.Xml.XmlTextWriter dtXmlWriter = new System.Xml.XmlTextWriter(dtFileStream, System.Text.Encoding.Unicode);
                    //Write to the file with the WriteXml Method - Writes the current data for the DataSet to the specified XmlWriter
                    dtOutput.WriteXml(dtXmlWriter);
                    i++;


                }

                iiceNotify.NotifySuccess(methodName, sendEmail, env);

            }
            catch (Exception e)
            {
                Console.WriteLine("Error processing data: {0}", e);
                //closeSQLConn(myConnection);
                iiceNotify.NotifyFailure(methodName, e);
                throw e;
            }

        }

        //Extract Coversion Templates
        public void ExportConversionTemplates(string env, bool sendEmail, string mydir)
        {

            string Name;
            string Temp_ID;
            string query;
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);
            try
            {
                Console.WriteLine("Export iice Attributes is starting...");
                mydir += string.Format(@"\iConversionTemplates\");
                Directory.CreateDirectory(mydir);
                Console.WriteLine("Pulling from: {0}", env);
                SqlConnection myConnection = iiceDataHandler.myConn(env);
                query = "SELECT [TEMP_ID],[OWNER_ID],[SRC_ONT],[DEST_ONT],[NAME],[DESCRIPTION], cast(cast(CONTENT as varbinary(max)) as varchar(max)) as Content,[LAST_MOD_BY_USR_ID],[CREATED],[UPDATED],[DELETED] FROM [ICEMAN].[T43]";
                SqlDataAdapter iconvtemplates = new SqlDataAdapter(query, myConnection);
                DataTable iconvtemp = new DataTable();
                iconvtemp.TableName = "ICEMAN.T43";
                //myConnection.Open();
                iconvtemplates.Fill(iconvtemp);

                if (iconvtemp == null)
                {
                    Console.WriteLine("Have finished running: {0}", methodName);
                    return;
                }
                int i = 0;

                foreach (DataRow row in iconvtemp.Rows)
                {
                    //Create a New DataTable that will store the results
                    DataTable dtOutput = new DataTable("dtOut");
                    //Clones the structure of the dtOutput DataTable as per the mtemplates, including all DataTable schemas and constraints.
                    dtOutput = iconvtemp.Clone();
                    //Add the Row(s) to the new datatable
                    dtOutput.Rows.Add(row.ItemArray);
                    //Get the value of the Temp_Id of the new Data Table
                    Temp_ID = dtOutput.Rows[0][0].ToString();
                    //Get the Value of the Name of the new Datatable
                    Name = dtOutput.Rows[0][4].ToString();
                    //Generate FileName
                    string filename = string.Format(@"{0}\{1}_{2}.xml", mydir, Name, Temp_ID);
                    //Create the FileStream to write with
                    System.IO.FileStream dtFileStream = new System.IO.FileStream(filename, System.IO.FileMode.Create);
                    //Create an XMLTextwriter with the filestream - Creates an instance of the XmlTextWriter class using the specified stream and encoding.
                    System.Xml.XmlTextWriter dtXmlWriter = new System.Xml.XmlTextWriter(dtFileStream, System.Text.Encoding.Unicode);
                    //Write to the file with the WriteXml Method - Writes the current data for the DataSet to the specified XmlWriter
                    dtOutput.WriteXml(dtXmlWriter);
                    i++;
                }
                iiceNotify.NotifySuccess(methodName, sendEmail, env);

            }
            catch (Exception e)
            {
                Console.WriteLine("Error processing data: {0}", e);
                ///iiceNotify.NotifyFailure(methodName);
                iiceNotify.NotifyFailure(methodName, e);
                //closeSQLConn(myConnection);
                throw e;
            }
        }

        //Extract Rules(this function can be removed i think)
        public void ExportRules(string env, bool sendEmail, string mydir)
        {
            Console.WriteLine("What would you like to pull out today?");
            Console.WriteLine("Rules: 1" + System.Environment.NewLine + "Sets: 2" + System.Environment.NewLine + "All: all");
            //string test = string.Format(Console.ReadLine().ToString());
            //switch (test)
            switch (Console.ReadLine().ToString())
            {
                case "1":
                    bool sucess = ExportEditRules(env, true, mydir);
                    if (sucess == true)
                    {
                        Console.WriteLine("Rule Extract Sucess");
                    }
                    else
                    {
                        Console.WriteLine("Rule Extract Failure");
                    }

                    break;

                case "2":
                    bool sucess2 = ExportAttributeSets(env, true, mydir);
                    if (sucess2 == true)
                    {
                        Console.WriteLine("Attribute Set Extract Sucess");
                    }
                    else
                    {
                        Console.WriteLine("Attribute Set Extract Failure");
                    }

                    break;

                case "all":
                    bool RulesSucess = ExportAttributeSets(env, true, mydir);
                    bool SetSucess = ExportEditRules(env, true, mydir);

                    if ((RulesSucess) & (SetSucess) == true)
                    {
                        Console.WriteLine("Attribute Set and Rule Extract Sucess");
                    }

                    else
                    {
                        if (RulesSucess == false)
                        {
                            Console.WriteLine("Rule Extract Failure");
                        }
                        if (SetSucess == false)
                        {
                            Console.WriteLine("Attribute Set Extract Failure");
                        }
                    }
                    break;

                default:
                    Console.WriteLine("invalid selection, its not that hard");
                    break;
            }

        }

        #endregion

    }
}
